import { describe, expect, it } from 'vitest';
import {
  formatPhoneDisplay,
  isValidIndianMobile,
  normalizePhone,
  PhoneSchema,
} from '../lib/phone';

describe('normalizePhone', () => {
  it('strips +91 prefix', () => expect(normalizePhone('+91 98765 43210')).toBe('9876543210'));
  it('strips 91 prefix without plus', () => expect(normalizePhone('919876543210')).toBe('9876543210'));
  it('strips leading trunk 0', () => expect(normalizePhone('09876543210')).toBe('9876543210'));
  it('strips spaces and dashes', () => expect(normalizePhone('98765-43210')).toBe('9876543210'));
  it('leaves bare 10 digits alone', () => expect(normalizePhone('9876543210')).toBe('9876543210'));
});

describe('isValidIndianMobile', () => {
  it('accepts valid mobiles', () => {
    expect(isValidIndianMobile('9876543210')).toBe(true);
    expect(isValidIndianMobile('+91 98765 43210')).toBe(true);
    expect(isValidIndianMobile('6123456789')).toBe(true);
  });
  it('rejects numbers starting with 0-5', () => {
    expect(isValidIndianMobile('5123456789')).toBe(false);
    expect(isValidIndianMobile('0123456789')).toBe(false);
  });
  it('rejects wrong lengths', () => {
    expect(isValidIndianMobile('987654321')).toBe(false);
    expect(isValidIndianMobile('98765432109')).toBe(false);
    expect(isValidIndianMobile('')).toBe(false);
  });
  it('rejects non-numeric input', () => expect(isValidIndianMobile('abcdefghij')).toBe(false));
});

describe('formatPhoneDisplay', () => {
  it('groups complete numbers 5+5', () =>
    expect(formatPhoneDisplay('9876543210')).toBe('98765 43210'));
  it('leaves partial input untouched', () => {
    expect(formatPhoneDisplay('98765')).toBe('98765');
    expect(formatPhoneDisplay('')).toBe('');
  });
});

describe('PhoneSchema', () => {
  it('accepts and normalizes valid input', () => {
    expect(PhoneSchema.parse('+91 98765 43210')).toBe('9876543210');
  });
  it('rejects invalid input with the design-system message', () => {
    const r = PhoneSchema.safeParse('12345');
    expect(r.success).toBe(false);
    if (!r.success) {
      expect(r.error.issues[0]?.message).toBe('Enter a valid 10-digit mobile number');
    }
  });
});
