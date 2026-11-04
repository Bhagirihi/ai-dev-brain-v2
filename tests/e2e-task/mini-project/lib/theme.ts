// Design tokens — single source of truth (see brain/DESIGN-SYSTEM.md).
// No hardcoded colors/sizes in components; import from here.

export const colors = {
  primary: '#1D4ED8',
  background: '#FFFFFF',
  surface: '#F3F4F6',
  text: '#111827',
  muted: '#6B7280',
  danger: '#DC2626',
  success: '#16A34A',
} as const;

export const fontSize = {
  body: 16,
  caption: 13,
} as const;

export const spacing = {
  xs: 4,
  sm: 8,
  md: 12,
  lg: 16,
  xl: 24,
  xxl: 32,
} as const;

export const radius = {
  sm: 6,
  md: 12,
} as const;
