// Env variables for intellisense autofill go here

interface ImportMetaEnv {
    readonly PUBLIC_STRIPE_TEST: string;
    readonly PUBLIC_STRIPE_KEY: string;
    readonly PUBLIC_TEN_DOLLAR_PRICE_ID_MONTHLY: string;
    readonly PUBLIC_TWENTY_DOLLAR_PRICE_ID_MONTHLY: string;
    readonly PUBLIC_FIFTY_DOLLAR_PRICE_ID_MONTHLY: string;
    readonly PUBLIC_HUNDRED_DOLLAR_PRICE_ID_MONTHLY: string;
    readonly PUBLIC_TWO_FIFTY_DOLLAR_PRICE_ID_MONTHLY: string;
    readonly PUBLIC_FIVE_HUNDRED_DOLLAR_PRICE_ID_MONTHLY: string;
    readonly PUBLIC_THOUSAND_DOLLAR_PRICE_ID_MONTHLY: string;
    readonly PUBLIC_TEN_DOLLAR_PRICE_ID: string;
    readonly PUBLIC_TWENTY_DOLLAR_PRICE_ID: string;
    readonly PUBLIC_FIFTY_DOLLAR_PRICE_ID: string;
    readonly PUBLIC_HUNDRED_DOLLAR_PRICE_ID: string;
    readonly PUBLIC_TWO_FIFTY_DOLLAR_PRICE_ID: string;
    readonly PUBLIC_FIVE_HUNDRED_DOLLAR_PRICE_ID: string;
    readonly PUBLIC_THOUSAND_DOLLAR_PRICE_ID: string;
}
  
interface ImportMeta {
    readonly env: ImportMetaEnv;
}