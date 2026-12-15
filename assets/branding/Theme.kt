package com.createapp.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Color

// Official Brand Colors — CreAte (Creator Attentive)
val TangerineLight = Color(0xFFF58A1F)
val TangerineDark = Color(0xFFFFA63E)
val MidnightNavy = Color(0xFF122347)
val DeepNavyBg = Color(0xFF0B1221)

val CreAteLightColors = lightColorScheme(
    primary = Color(0xFFF58A1F),
    onPrimary = Color(0xFF122347),
    primaryContainer = Color(0xFFFFF0DB),
    onPrimaryContainer = Color(0xFF3A1E00),
    secondary = Color(0xFF122347),
    onSecondary = Color(0xFFFFFFFF),
    background = Color(0xFFF8FAFC),
    onBackground = Color(0xFF122347),
    surface = Color(0xFFFFFFFF),
    onSurface = Color(0xFF122347),
    surfaceVariant = Color(0xFFEDF2F7),
    onSurfaceVariant = Color(0xFF526482),
    outline = Color(0xFFD5DFEC)
)

val CreAteDarkColors = darkColorScheme(
    primary = Color(0xFFFFA63E),
    onPrimary = Color(0xFF1A1000),
    primaryContainer = Color(0xFF4D2800),
    onPrimaryContainer = Color(0xFFFFDDB8),
    secondary = Color(0xFF8CB4FF),
    onSecondary = Color(0xFF0B1B3D),
    background = Color(0xFF0B1221),
    onBackground = Color(0xFFF1F5F9),
    surface = Color(0xFF131E35),
    onSurface = Color(0xFFF1F5F9),
    surfaceVariant = Color(0xFF1B2A4A),
    onSurfaceVariant = Color(0xFF94A3B8),
    outline = Color(0xFF2A3B5E)
)

@Immutable
data class CreAteStatusColors(
    val readyText: Color,
    val readyBg: Color,
    val warningText: Color,
    val warningBg: Color,
    val blockedText: Color,
    val blockedBg: Color
)

val LightStatusColors = CreAteStatusColors(
    readyText = Color(0xFF15803D),
    readyBg = Color(0xFFDCFCE7),
    warningText = Color(0xFFB45309),
    warningBg = Color(0xFFFEF3C7),
    blockedText = Color(0xFFDC2626),
    blockedBg = Color(0xFFFEE2E2)
)

val DarkStatusColors = CreAteStatusColors(
    readyText = Color(0xFF4ADE80),
    readyBg = Color(0xFF0F2E1D),
    warningText = Color(0xFFFBBF24),
    warningBg = Color(0xFF33240B),
    blockedText = Color(0xFFF87171),
    blockedBg = Color(0xFF3B1418)
)

val LocalCreAteStatusColors = staticCompositionLocalOf { LightStatusColors }

@Composable
fun CreAteTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    content: @Composable () -> Unit
) {
    val colorScheme = if (darkTheme) CreAteDarkColors else CreAteLightColors
    val statusColors = if (darkTheme) DarkStatusColors else LightStatusColors

    CompositionLocalProvider(LocalCreAteStatusColors provides statusColors) {
        MaterialTheme(
            colorScheme = colorScheme,
            content = content
        )
    }
}
