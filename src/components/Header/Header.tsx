import { Fragment, FunctionComponent } from "preact";
import { useContext, useEffect } from 'preact/hooks';
import styles from "./Header.module.scss";
import links from "../../utils/links";
import Switcher from "../Switcher/Switcher";

interface HeaderProps {
  isLightMode: boolean;
  setIsLightMode: (isLightMode: boolean) => void;
}

const Header: FunctionComponent<HeaderProps> = ({ isLightMode, setIsLightMode }) => {
  return (
    <Fragment>
      <div className={styles.topBannerWrapper}>
        {/* Top banner */}
        <a href={links.apac24.url}>
          <div className={styles.callToAction}>
          ANNOUNCEMENT: Live Wireshark University & Allegro Packets online APAC Wireshark Training Session <br/>
          July 17th, 2024 | 10:00am-11:55am SGT (UTC+8) | Online
          </div>
        </a>
        <Switcher isLightMode={isLightMode} setIsLightMode={setIsLightMode} />
      </div>
      <header className={styles.header}>
        <div className={styles.headerWrapper}>
          <a href="/">
            <img
              alt="Wireshark logo"
              src="/assets/img/wireshark-logo.png"
              height="40px"
              width="150px"
            />
          </a>
          <input type="checkbox" id={styles.headerMenuToggle} />
          <label for={styles.headerMenuToggle} id={styles.hamburgerLabel}>
            <span className={styles.navicon}></span>
          </label>
          <nav className={styles.mainNav} role="navigation" aria-label="Main">
            <ul>
              <li>
                <a href={links.news.url}>{links.news.name}</a>
              </li>
              <li>
                <a href={links.learn.url}>{links.learn.name}</a>
              </li>
              <li>
                <a href={links.sharkFest.url}>{links.sharkFest.name}</a>
              </li>
              <li aria-haspopup="true">
                <a href="#">
                  {links.getAcquainted.name}
                  <img
                    src={isLightMode ? "/assets/icons/angle-arrow-down.svg" : "/assets/icons/angle-down-white.svg"}
                    alt="Angle arrow down"
                  />
                </a>
                <ul className={styles.mainNavDropDown}>
                  {links.getAcquainted.subLinks.map((subLink) => (
                    <li>
                      <a href={subLink.url}>{subLink.name}</a>
                    </li>
                  ))}
                </ul>
              </li>
              <li aria-haspopup="true">
                <a href="#">
                  {links.getHelp.name}
                  <img
                    src={isLightMode ? "/assets/icons/angle-arrow-down.svg" : "/assets/icons/angle-down-white.svg"}
                    alt="Angle arrow down"
                  />
                </a>
                <ul className={styles.mainNavDropDown}>
                  {links.getHelp.subLinks.map((subLink) => (
                    <li>
                      <a href={subLink.url}>{subLink.name}</a>
                    </li>
                  ))}
                </ul>
              </li>
              <li aria-haspopup="true">
                <a href="#">
                  {links.develop.name}
                  <img
                    src={isLightMode ? "/assets/icons/angle-arrow-down.svg" : "/assets/icons/angle-down-white.svg"}
                    alt="Angle arrow down"
                  />
                </a>
                <ul className={styles.mainNavDropDown}>
                  {links.develop.subLinks.map((subLink) => (
                    <li>
                      <a href={subLink.url}>{subLink.name}</a>
                    </li>
                  ))}
                </ul>
              </li>
              <li>
                <a href={links.shop.url}>{links.shop.name}</a>
              </li>
              <li>
                <a href={links.members.url}>{links.members.name}</a>
              </li>
            </ul>
          </nav>
          <a href={links.donate.url}>
            <button type="button" className={styles.donateButton}>
              {links.donate.name}
            </button>
          </a>
        </div>
      </header>
    </Fragment>
  );
};

export default Header;
