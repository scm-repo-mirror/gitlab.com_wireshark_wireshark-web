// Env variables for intellisense autofill go here

interface ImportMetaEnv {
    readonly PUBLIC_STRIPE_TEST: string;
    readonly PUBLIC_DEFAULT_PRICE_ID: string;
}
  
interface ImportMeta {
    readonly env: ImportMetaEnv;
}