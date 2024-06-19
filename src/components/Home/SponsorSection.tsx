import styles from "./Homepage.module.scss";

const SponsorSection: preact.FunctionComponent = () => {
  return (
    <section id={styles.sponsors}>
      <div className={styles.sponsorWrapper}>
        {/* <Carousel data={sponsorLinks} /> */}
        {/* <h3>Huge thank you to our Platinum Sponsors</h3> */}
        <div>
          <img src="/assets/img/sponsors/endace_big.png" alt="Endace Logo" />
          <img src="/assets/img/sponsors/liveaction.png" alt="LiveAction Logo" />
        </div>
        <h3>
          <a id="homeMemberLink" className="aDark" href="/members">
            Meet our members & sponsors
          </a>{" "}
        </h3>
      </div>
    </section>
  );
};

export default SponsorSection;
