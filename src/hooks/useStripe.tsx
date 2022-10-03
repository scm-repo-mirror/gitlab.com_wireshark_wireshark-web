import { stripeRedirects } from "../utils/links";
import { stripePromise } from "../utils/stripe";

const useStripe = () => {
    const handleDonateClick = async () => {
        const stripe = await stripePromise;
        const { error } = await stripe.redirectToCheckout({
          lineItems: [{
            price: import.meta.env.PUBLIC_DEFAULT_PRICE_ID,
            quantity: 1
          }],
          mode: 'subscription',
          successUrl: stripeRedirects.localSuccess,
          cancelUrl: stripeRedirects.localCancel
        });
    }
    
    return { handleDonateClick }
}

export default useStripe