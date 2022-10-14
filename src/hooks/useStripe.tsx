import { stripeRedirects } from "../utils/links";
import { stripePromise } from "../utils/stripe";

export type PaymentModes = "subscription" | "payment";

const useStripe = () => {
  const handleDonateClick = async (
    priceId: string,
    paymentMode: PaymentModes
  ) => {
    const stripe = await stripePromise;
    const { error } = await stripe.redirectToCheckout({
      lineItems: [
        {
          price: priceId,
          quantity: 1,
        },
      ],
      mode: paymentMode,
      successUrl: stripeRedirects.localSuccess,
      cancelUrl: stripeRedirects.localCancel,
    });
  };

  return { handleDonateClick };
};

export default useStripe;
