import styles from "./Homepage.module.scss";

const SponsorSection: preact.FunctionComponent = () => {
  return (
    <section id={styles.sponsors}>
      <div className={styles.sponsorWrapper}>
        {/* <Carousel data={sponsorLinks} /> */}
        <h2>Platinum Member</h2>
        <div>
          <img src="/assets/img/sponsors/endace_big.png" alt="Endace Logo" />
          {/* <img src="/assets/img/sponsors/liveaction.png" alt="LiveAction Logo" /> */}
        </div>
        <p>
          <a id="homeMemberLink" className="aDark" href="/members">
            Meet our members & sponsors
          </a>{" "}
        </p>
      </div>
    </section>
  );
};

export default SponsorSection;
