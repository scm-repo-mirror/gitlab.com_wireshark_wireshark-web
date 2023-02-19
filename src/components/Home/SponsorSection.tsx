import styles from "./Homepage.module.scss";
import { sponsorLinks } from "../../utils/links";

const SponsorSection: preact.FunctionComponent = () => {
  return (
    <section id={styles.sponsors}>
      <div className={styles.sponsorWrapper}>
        <ul>
          {sponsorLinks.map((sponsor) => (
            <li>
              <img alt={sponsor + " logo"} src={sponsor.imgPath} />
            </li>
          ))}
        </ul>
        <h3>
          <a className="aDark" href="/members">
            Meet our members
          </a>{" "}
        </h3>
      </div>
    </section>
  );
};

export default SponsorSection;
