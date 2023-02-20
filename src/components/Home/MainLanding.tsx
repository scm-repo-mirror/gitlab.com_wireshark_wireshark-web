import { FunctionComponent } from "preact";
import useScrollToDownloads from "../../hooks/useScrollToDownloads";
import styles from "./Homepage.module.scss";

const MainLanding: FunctionComponent = () => {
  const { handleDownloadClick } = useScrollToDownloads();

  return (
    <section id={styles.mainLanding}>
      <div className={styles.mainWrapper}>
        <div className={styles.leftSide}>
          <a onClick={handleDownloadClick}>
            <img
              src="/assets/icons/wireshark-fin.png"
              srcset="/assets/icons/wireshark-fin@2x.png 2x"
              alt="Wireshark fin"
              width="30px"
              height="30px"
            />
            <h2>Download Wireshark Now</h2>
            <img
              src="/assets/icons/right-arrow-blue.png"
              alt="Right arrow"
              width="25px"
              height="14px"
              className={styles.rightArrow}
            />
          </a>
          <h1>The world's most popular network protocol analyzer</h1>
          <h3>
            Get started with Wireshark today and see why it is the standard
            across many commercial and non-profit enterprises.
          </h3>
          <button onClick={handleDownloadClick} className="primary-button">
            Get started
          </button>
        </div>
        <div className={styles.rightSide}>
          <img src="/assets/img/wireshark.webp" alt="Wireshark home screen" />
        </div>
      </div>
    </section>
  );
};

export default MainLanding;
