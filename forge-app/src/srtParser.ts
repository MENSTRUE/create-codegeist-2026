/**
 * CreAte — Deterministic .srt Transcript Parser & Pacing Analyzer
 * Runs natively inside Atlassian Forge (0ms cold start, zero API cost).
 */

export interface SrtCue {
  index: number;
  startSec: number;
  endSec: number;
  startRaw: string;
  endRaw: string;
  text: string;
}

export interface DeadAirGap {
  start: string;
  end: string;
  gapSec: number;
}

export interface SrtAnalysisResult {
  hasSrt: boolean;
  cueCount: number;
  actualDurationSec: number;
  wordCount: number;
  wpm: number;
  hookPreview: string;
  hookWordCount: number;
  deadAirGaps: DeadAirGap[];
  fullText: string;
}

function toSeconds(ts: string): number {
  const clean = ts.trim().replace(',', '.');
  const parts = clean.split(':');
  if (parts.length !== 3) return 0;
  const h = parseFloat(parts[0]) || 0;
  const m = parseFloat(parts[1]) || 0;
  const s = parseFloat(parts[2]) || 0;
  return h * 3600 + m * 60 + s;
}

export function parseSrt(srtContent: string): SrtCue[] {
  if (!srtContent || !srtContent.trim()) return [];
  const blocks = srtContent.replace(/\r\n/g, '\n').trim().split(/\n\s*\n/);
  const cues: SrtCue[] = [];

  for (const block of blocks) {
    const lines = block.split('\n').map((l) => l.trim()).filter(Boolean);
    if (lines.length < 2) continue;

    const timeLineIdx = lines.findIndex((l) => l.includes('-->'));
    if (timeLineIdx === -1) continue;

    const [startRaw, endRaw] = lines[timeLineIdx].split('-->').map((s) => s.trim());
    const text = lines.slice(timeLineIdx + 1).join(' ').replace(/<[^>]+>/g, '').trim();

    cues.push({
      index: parseInt(lines[0], 10) || cues.length + 1,
      startSec: toSeconds(startRaw),
      endSec: toSeconds(endRaw),
      startRaw: startRaw.split(',')[0],
      endRaw: endRaw.split(',')[0],
      text
    });
  }
  return cues;
}

export function analyzeSrt(srtContent: string, hookWindowSec = 15): SrtAnalysisResult {
  const cues = parseSrt(srtContent);
  if (cues.length === 0) {
    return {
      hasSrt: false,
      cueCount: 0,
      actualDurationSec: 0,
      wordCount: 0,
      wpm: 0,
      hookPreview: '',
      hookWordCount: 0,
      deadAirGaps: [],
      fullText: ''
    };
  }

  const actualDurationSec = Math.round(cues[cues.length - 1].endSec);
  const fullText = cues.map((c) => c.text).join(' ');
  const words = fullText.split(/\s+/).filter(Boolean);
  const wordCount = words.length;
  const durationMin = Math.max(actualDurationSec / 60, 0.1);
  const wpm = Math.round(wordCount / durationMin);

  const hookCues = cues.filter((c) => c.startSec <= hookWindowSec);
  const hookPreview = hookCues.map((c) => c.text).join(' ').trim();
  const hookWordCount = hookPreview ? hookPreview.split(/\s+/).filter(Boolean).length : 0;

  const deadAirGaps: DeadAirGap[] = [];
  for (let i = 1; i < cues.length; i++) {
    const gap = cues[i].startSec - cues[i - 1].endSec;
    if (gap >= 2.5) {
      deadAirGaps.push({
        start: cues[i - 1].endRaw,
        end: cues[i].startRaw,
        gapSec: Number(gap.toFixed(1))
      });
    }
  }

  return {
    hasSrt: true,
    cueCount: cues.length,
    actualDurationSec,
    wordCount,
    wpm,
    hookPreview,
    hookWordCount,
    deadAirGaps,
    fullText
  };
}
