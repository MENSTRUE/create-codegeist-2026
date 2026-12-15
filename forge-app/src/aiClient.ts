/**
 * CreAte — Resilient Forge <-> Hugging Face Spaces AI Client
 * Enforces an 18-second timeout guard (well under Forge's 25s limit) and falls back
 * gracefully to local deterministic JS auditing so the panel NEVER crashes.
 */

import { fetch } from '@forge/api';
import { analyzeSrt } from './srtParser';

const HF_SPACE_URL = process.env.CREATE_AI_ENDPOINT || 'https://YOUR-USERNAME-create-ai-engine.hf.space';
const TIMEOUT_MS = 18000;

export interface AuditPayload {
  issue_key: string;
  title: string;
  script_text: string;
  srt_content?: string;
  thumbnail_base64?: string;
  playbook: {
    format: string;
    min_duration_sec: number;
    max_duration_sec: number;
    hook_window_sec: number;
    required_points: string[];
  };
  past_episodes: Array<{ key: string; title: string }>;
}

function jaccardSimilarity(a: string, b: string): number {
  const setA = new Set(a.toLowerCase().replace(/[^a-z0-9\s]/g, '').split(/\s+/).filter((w) => w.length > 2));
  const setB = new Set(b.toLowerCase().replace(/[^a-z0-9\s]/g, '').split(/\s+/).filter((w) => w.length > 2));
  if (setA.size === 0 || setB.size === 0) return 0;
  let intersection = 0;
  setA.forEach((w) => { if (setB.has(w)) intersection++; });
  return intersection / (setA.size + setB.size - intersection);
}

function runLocalFallbackAudit(payload: AuditPayload) {
  const srt = analyzeSrt(payload.srt_content || '', payload.playbook.hook_window_sec);
  const fullCorpus = `${payload.title} ${payload.script_text} ${srt.fullText}`.toLowerCase();

  let maxSim = 0;
  let matchedIssue = '';
  let matchedTitle = '';
  for (const ep of payload.past_episodes) {
    const sim = jaccardSimilarity(payload.title, ep.title);
    if (sim > maxSim) {
      maxSim = sim;
      matchedIssue = ep.key;
      matchedTitle = ep.title;
    }
  }

  const playbookAudit = payload.playbook.required_points.map((req) => {
    const tokens = req.toLowerCase().split(/\s+/).filter((w) => w.length > 3);
    const hits = tokens.filter((t) => fullCorpus.includes(t)).length;
    const confidence = tokens.length ? hits / tokens.length : 0;
    return {
      requirement: req,
      passed: confidence >= 0.35,
      confidence: Number(confidence.toFixed(2)),
      evidence: confidence >= 0.35 ? 'Detected via Fast Local Mode' : 'Missing in draft/transcript'
    };
  });

  const passedCount = playbookAudit.filter((p) => p.passed).length;
  const playbookScore = playbookAudit.length ? (passedCount / playbookAudit.length) * 50 : 50;
  const uniqueScore = maxSim >= 0.5 ? 10 : 30;
  const durationOk = !srt.hasSrt || (srt.actualDurationSec >= payload.playbook.min_duration_sec && srt.actualDurationSec <= payload.playbook.max_duration_sec);
  const durationScore = durationOk ? 20 : 5;
  const readinessScore = Math.round(playbookScore + uniqueScore + durationScore);

  return {
    engine: 'forge-local-fallback',
    fallback_notice: 'Deep AI server warming up — showing fast deterministic audit. Click Retry Deep AI Scan.',
    readiness_score: readinessScore,
    verdict: readinessScore >= 80 ? 'READY_TO_SHIP' : readinessScore >= 50 ? 'NEEDS_ATTENTION' : 'NEEDS_REVISION',
    playbook_audit: playbookAudit,
    topic_overlap: {
      status: maxSim >= 0.5 ? 'HIGH_OVERLAP' : 'UNIQUE',
      max_similarity: Number(maxSim.toFixed(2)),
      matched_issue: matchedIssue,
      matched_title: matchedTitle
    },
    srt_analysis: {
      has_srt: srt.hasSrt,
      actual_duration_sec: srt.actualDurationSec,
      duration_status: !srt.hasSrt ? 'NO_SRT' : durationOk ? 'OK' : 'OUT_OF_RANGE',
      wpm: srt.wpm,
      dead_air_gaps: srt.deadAirGaps,
      hook_preview: srt.hookPreview,
      hook_score: srt.hookWordCount >= 12 ? 75 : 40
    },
    thumbnail_analysis: {
      has_thumbnail: Boolean(payload.thumbnail_base64),
      clip_alignment_score: null,
      issues: payload.thumbnail_base64 ? ['Deep CLIP check pending server warm-up'] : ['No thumbnail attached yet']
    },
    recommendations: playbookAudit.filter((p) => !p.passed).map((p) => `Add missing playbook item: ${p.requirement}`)
  };
}

export async function runHybridAudit(payload: AuditPayload) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);

  try {
    const res = await fetch(`${HF_SPACE_URL}/api/v1/audit/full`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
      signal: controller.signal
    });

    clearTimeout(timer);
    if (!res.ok) {
      console.warn(`HF AI Engine HTTP ${res.status}, switching to local fallback`);
      return runLocalFallbackAudit(payload);
    }
    return await res.json();
  } catch (err) {
    clearTimeout(timer);
    console.warn('HF AI Engine timeout/error, using local fallback:', err);
    return runLocalFallbackAudit(payload);
  }
}
