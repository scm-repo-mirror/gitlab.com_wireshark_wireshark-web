export const CUSTOM_ONE_TIME_LINK = "https://donate.stripe.com/3cs1559ne3kMa4M3cc";

const ONE_TIME_LINKS: Record<number, string> = {
  5: "https://donate.stripe.com/14k01142Uf3u3GobIJ",
  10: "https://donate.stripe.com/bIY15542U9Ja6SAdQS",
  20: "https://donate.stripe.com/9AQ8xxgPGcVma4M28b",
  50: "https://donate.stripe.com/14k3dd8ja2gIa4McMQ",
  100: "https://donate.stripe.com/7sI1557f61cE6SAdQV",
};

const MONTHLY_LINKS: Record<number, string> = {
  5: "https://buy.stripe.com/fZe2997f69Ja90I4gm",
  10: "https://buy.stripe.com/9AQaFFeHycVm7WE28f",
  20: "https://buy.stripe.com/aEU6pp1UM5sU7WE7sA",
  50: "https://buy.stripe.com/dR63ddbvmaNeel2eV3",
  100: "https://buy.stripe.com/8wM011fLC3kMgtaeV4",
};

export const AMOUNTS = [5, 10, 20, 50, 100] as const;

export function getDonationLink(amount: number, frequency: "monthly" | "one_time"): string {
  const links = frequency === "monthly" ? MONTHLY_LINKS : ONE_TIME_LINKS;
  return links[amount] ?? CUSTOM_ONE_TIME_LINK;
}
