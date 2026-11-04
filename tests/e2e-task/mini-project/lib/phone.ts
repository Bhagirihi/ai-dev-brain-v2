import { z } from 'zod';

/**
 * Normalize user-typed input to bare digits, stripping a leading country
 * code (+91 / 91) or trunk prefix (0). Returns digits only, unvalidated.
 */
export function normalizePhone(raw: string): string {
  const digits = raw.replace(/\D/g, '');
  if (digits.length === 12 && digits.startsWith('91')) return digits.slice(2);
  if (digits.length === 11 && digits.startsWith('0')) return digits.slice(1);
  return digits;
}

/** Indian mobile: exactly 10 digits, first digit 6–9. */
export function isValidIndianMobile(raw: string): boolean {
  return /^[6-9]\d{9}$/.test(normalizePhone(raw));
}

/**
 * Display formatting: 5+5 grouping (98765 43210). Returns the input
 * unchanged when it isn't a complete 10-digit number, so partial typing
 * never jumps around.
 */
export function formatPhoneDisplay(raw: string): string {
  const digits = normalizePhone(raw);
  if (digits.length !== 10) return raw;
  return `${digits.slice(0, 5)} ${digits.slice(5)}`;
}

/** Boundary schema for any phone value entering the app (forms, API). */
export const PhoneSchema = z
  .string()
  .transform((s) => normalizePhone(s))
  .refine((d) => /^[6-9]\d{9}$/.test(d), {
    message: 'Enter a valid 10-digit mobile number',
  });

export type Phone = z.infer<typeof PhoneSchema>;
