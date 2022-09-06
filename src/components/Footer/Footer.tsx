import styles from "./Footer.module.scss";
import { useContext } from "preact/hooks";
import { DonationsEnabledContext } from "../AppWrapper/AppWrapper";

const Footer = () => {
  const showDonations = useContext(DonationsEnabledContext);

  return (
    <section id={styles.footer}>
      <div className={styles.leftSide}>
        <img
          alt="Wireshark logo footer"
          src="/wireshark-logo.png"
          height="40px"
          width="150px"
        />
        <p>© {new Date().getFullYear()} Wireshark Foundation</p>
        <a href="https://www.facebook.com/WiresharkNews/" target="_blank">
          Facebook
        </a>
        <span>•</span>
        <a href="https://twitter.com/WiresharkNews" target="_blank">
          {" "}
          Twitter
        </a>
        <span>•</span>
        <a
          href="https://www.youtube.com/c/SharkFestWiresharkDeveloperandUserConference"
          target="_blank"
        >
          {" "}
          YouTube
        </a>
      </div>
      <div className={styles.center}>
        <ul>
          <li>Get Wireshark</li>
          <li>
            <a href="#">Download</a>
          </li>
          <li>
            <a href="#">Mailing Lists</a>
          </li>
          <li>
            <a href="#">Code of Conduct</a>
          </li>
        </ul>
        <ul>
          <li>Get Help</li>
          <li>
            <a href="https://ask.wireshark.org">Ask a Question</a>
          </li>
          <li>
            <a href="#">Documentation</a>
          </li>
          <li>
            <a href="#">FAQs</a>
          </li>
          <li>
            <a href="#">Online Tools</a>
          </li>
          <li>
            <a href="https://gitlab.com/wireshark/wireshark/-/wikis">Wiki</a>
          </li>
        </ul>
      </div>
      <div className={styles.rightSide}>
        <ul>
          <li>Contribute</li>
          <li>
            <a href="#">Get Involved</a>
          </li>
          <li>
            <a href="#">Developer's Guide</a>
          </li>
          <li>
            <a href="#">Browse the Code</a>
          </li>
          <li>
            <a href="#">Latest Builds</a>
          </li>
          <li>
            <a href="#">Online Tools</a>
          </li>
          <li>
            <a href="#">Authors</a>
          </li>
          {showDonations ? (
            <li>
              <a href="#">Donate</a>
            </li>
          ) : null}
          <li>
            <a href="https://gitlab.com/wireshark/wireshark/-/wikis">Wiki</a>
          </li>
        </ul>
        <ul>
          <li>Learn</li>
          <li>
            <a href="https://sharkfest.wireshark.org">SharkFest</a>
          </li>
          <li>
            <a href="https://www.youtube.com/c/SharkFestWiresharkDeveloperandUserConference">
              SharkFest YouTube
            </a>
          </li>
          <li>
            <a href="https://blog.wireshark.org">Blog</a>
          </li>
        </ul>
      </div>
    </section>
  );
};

export default Footer;
