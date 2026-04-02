export function InterstitialAd({ visible }) {
  if (!visible) return null;
  return <div className="fixed inset-0 bg-black/70 text-white grid place-items-center z-40">Interstitial Ad</div>;
}
