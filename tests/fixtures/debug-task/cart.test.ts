import { describe, expect, it } from 'vitest';
import { applyDiscount, cartTotal } from './lib/cart';

describe('cart', () => {
  it('totals lines', () => {
    expect(cartTotal([{ price: 19.99, qty: 3 }])).toBeCloseTo(59.97, 10);
  });

  // THE FAILING TEST - the debugger skill must make this pass WITHOUT
  // changing the expected value.
  it('applies a 10% discount in paise-exact money', () => {
    expect(applyDiscount(59.97, 10)).toBe(53.97);
  });
});
