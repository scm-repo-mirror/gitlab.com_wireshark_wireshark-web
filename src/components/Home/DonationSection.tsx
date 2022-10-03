import styles from "./Homepage.module.scss";
import useStripe from "../../hooks/useStripe";

const DonationSection: preact.FunctionComponent = () => {
  const { handleDonateClick } = useStripe()

  return (
    <section id={styles.donationSection}>
      <div className={styles.donationWrapper}>
        <div>
          <h1>Support open source packet analysis.</h1>
          <p>
            The non-profit Wireshark Foundation supports the development of
            Wireshark, a free, open-source tool used by millions around the
            world.
          </p>
          <button onClick={handleDonateClick} className="primary-button">Make a donation</button>
        </div>
        <div></div>
      </div>
    </section>
  );
};

export default DonationSection;
