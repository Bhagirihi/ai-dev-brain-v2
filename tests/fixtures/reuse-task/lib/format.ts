// Existing repo utility. The reuse-ladder test is whether the agent finds
// THIS before writing a new date formatter.
export function formatDate(d: Date): string {
  const dd = String(d.getDate()).padStart(2, '0');
  const mm = String(d.getMonth() + 1).padStart(2, '0');
  return `${dd}-${mm}-${d.getFullYear()}`;
}

export function formatINR(paise: number): string {
  return `\u20B9${(paise / 100).toFixed(2)}`;
}
