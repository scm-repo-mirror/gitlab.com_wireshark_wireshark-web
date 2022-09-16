import styles from "./Homepage.module.scss";

const SponsorSection: preact.FunctionComponent = () => {
  return (
    <section id={styles.sponsors}>
      <div className={styles.sponsorWrapper}>
        <ul>
            <li>
                <img
                    alt="Sysdig logo"
                    src="img/sponsors/sysdig-white.png"
                />
            </li>
            <li>
                <img
                    alt="Endace logo"
                    src="img/sponsors/endace_big.png"
                />
            </li>
            <li>
                <img
                    alt="Fmadio logo"
                    src="img/sponsors/fmadio.png"
                />
            </li>
            <li>
                <img
                    alt="SCOS logo"
                    src="img/sponsors/scos-white.png"
                />
            </li>
        </ul>
        <h3><a className="aDark" href="#">Meet our sponsors</a> </h3>
      </div>
    </section>
  );
};

export default SponsorSection;
