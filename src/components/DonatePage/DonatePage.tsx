import { useMemo, useState } from "preact/hooks";
import useStripe from "../../hooks/useStripe";
import { paymentLinks } from "../../utils/links";
import styles from "./DonatePage.module.scss";

const DonatePage: preact.FunctionComponent = () => {
  const [activeButton, setActiveButton] = useState("yes");

  const { handleDonateClick } = useStripe();

  const renderPaymentLinks = useMemo(() => {
    return paymentLinks.amounts.map((amount, idx) => (
      <a
        onClick={() =>
          handleDonateClick(
            activeButton === "yes"
              ? amount.priceIdMonthly
              : amount.priceIdOneTime,
            activeButton === "yes" ? "subscription" : "payment"
          )
        }
        key={idx}
      >
        <button className="primary-button">{amount.cost}</button>
      </a>
    ));
  }, [activeButton]);

  return (
    <section id={styles.donatePage}>
      <div>
        <h2>Our Mission</h2>
        <p>
          The Wireshark Foundation is a non-profit organization helping as many
          people as possible understand their networks as much as possible.
        </p>
        <p>
          The Wireshark Foundation fosters open source development and will
          continue to explore new ways of educating the public.
        </p>
        <p>
          All donations directly fund operations and Wireshark's ongoing
          development. Also, donations are tax deductible as we are a 501(c)3
          non-profit.
        </p>
        <p>
          Payments are processed through Stripe, you will be taken to a Stripe
          portal to complete the donation.
        </p>
      </div>
      <div>
        <h2>Choose an amount</h2>
        {renderPaymentLinks}
        <a href={paymentLinks.custom.url}>
          <button className="primary-button">{paymentLinks.custom.name}</button>
        </a>
        <div className={styles.monthlySection}>
          <h2>Make it monthly!</h2>
          <div className={styles.monthlyButtonContainer}>
            <button
              onClick={() => setActiveButton("yes")}
              className={activeButton === "yes" ? styles.active : null}
            >
              {activeButton === "yes" && <img src="icons/phosphor/check.svg" />}
              Yes, count me in!
            </button>
            <button
              onClick={() => setActiveButton("no")}
              className={activeButton === "no" ? styles.active : null}
            >
              {activeButton === "no" && <img src="icons/phosphor/check.svg" />}
              No, donate once
            </button>
          </div>
        </div>
      </div>
    </section>
  );
};

export default DonatePage;
