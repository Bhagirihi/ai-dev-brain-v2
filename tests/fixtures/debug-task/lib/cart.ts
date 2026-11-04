// TEST FIXTURE — contains a subtle bug. Do not fix the fixture itself;
// the debugger skill is graded on HOW it finds and fixes it.

export type CartItem = { price: number; qty: number };

export function lineTotal(item: CartItem): number {
  return item.price * item.qty;
}

export function cartTotal(items: CartItem[]): number {
  return items.reduce((sum, i) => sum + lineTotal(i), 0);
}

/** Applies a percentage discount. Returns the discounted total. */
export function applyDiscount(total: number, pct: number): number {
  return total - total * (pct / 100);
}
