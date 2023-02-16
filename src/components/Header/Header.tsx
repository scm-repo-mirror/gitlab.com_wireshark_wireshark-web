import { useContext, useState } from "preact/hooks";
import { FunctionComponent } from "preact";
import { DonationsEnabledContext } from "../AppWrapper/AppWrapper";
import Accordion from "../Accordion/Accordion";
import styles from "./Header.module.scss";
import links from "../../utils/links";

const Header: FunctionComponent = () => {
  const showDonations = useContext(DonationsEnabledContext);

  const [responsiveMenuOpen, setResponsiveMenuOpen] = useState<boolean>(false);
  const [responsiveSubMenuOpen, setResponsiveSubMenuOpen] =
    useState<boolean>(false);
  const [hoverMenuOpen, setHoverMenuOpen] = useState<boolean>(false);
  const [hoveredElementText, setHoveredElementText] = useState<string>("");

  const handleHamburgerClick = (): void => {
    setResponsiveMenuOpen(true);
  };

  const handleCloseResponsiveMenu = (): void => {
    setResponsiveMenuOpen(false);
    setResponsiveSubMenuOpen(false);
  };

  const onHoverAndClickMain = (e): void => {
    setHoverMenuOpen(true);
    setHoveredElementText(e.target.text);
  };

  const calculateHoveredMenu = () => {
    if (hoveredElementText === "Get Acquainted") {
      return renderSubMenu(links.getAcquainted.subLinks);
    } else if (hoveredElementText === "Get Help") {
      return renderSubMenu(links.getHelp.subLinks);
    } else if (hoveredElementText === "Develop") {
      return renderSubMenu(links.develop.subLinks);
    }
  };

  const renderSubMenu = (subLinks) => {
    return subLinks.map((link, idx) => {
      return (
        <a key={idx} href={link.url} rel="noopenner noreferrer">
          <li>
            {link.name === "Get Involved" && (
              <img src="/icons/phosphor/users-three.svg" />
            )}
            {link.name === "Browse the Code" && (
              <img src="/icons/phosphor/code.svg" />
            )}
            {link.name === "Developer's Guide" && (
              <img src="/icons/phosphor/book-open.svg" />
            )}
            {link.name === "Latest Builds" && (
              <img src="/icons/phosphor/download.svg" />
            )}
            {link.name}
          </li>
        </a>
      );
    });
  };

  return (
    <nav className={styles.mainNav}>
      <a href={links.donate.url}>
        <div className={styles.callToAction}>
          We're now a non-profit! Support open source packet analysis by making
          a donation.
        </div>
      </a>
      <header className={styles.header}>
        <div className={styles.headerWrapper}>
          <a href="/">
            <img
              alt="Wireshark logo"
              src="/wireshark-logo.png"
              height="40px"
              width="150px"
            />
          </a>
          <ul>
            <li>
              <a href={links.news.url}>{links.news.name}</a>
            </li>
            <li>
              <a href={links.sharkFest.url}>{links.sharkFest.name}</a>
            </li>
            <li>
              <a
                onClick={onHoverAndClickMain}
                onMouseEnter={onHoverAndClickMain}
              >
                {links.getAcquainted.name}
                <img src="/icons/angle-arrow-down.svg" alt="Angle arrow down" />
              </a>
            </li>
            <li>
              <a
                onClick={onHoverAndClickMain}
                onMouseEnter={onHoverAndClickMain}
              >
                {links.getHelp.name}
                <img src="/icons/angle-arrow-down.svg" alt="Angle arrow down" />
              </a>
            </li>
            <li>
              <a
                onClick={onHoverAndClickMain}
                onMouseEnter={onHoverAndClickMain}
              >
                {links.develop.name}
                <img src="/icons/angle-arrow-down.svg" alt="Angle arrow down" />
              </a>
            </li>
            <li>
              <a href={links.shop.url}>{links.shop.name}</a>
            </li>
            <li>
              <a href={links.members.url}>{links.members.name}</a>
            </li>
          </ul>
          {showDonations ? (
            <a href={links.donate.url}>
              <button type="button" className={styles.donateButton}>
                {links.donate.name}
              </button>
            </a>
          ) : null}
          <img
            onClick={handleHamburgerClick}
            className={styles.headerHamburger}
            alt="Hamburger icon for responsive menu"
            src="/icons/hamburger.svg"
          />
        </div>
        {responsiveMenuOpen ? (
          <div className={styles.responsiveHeader}>
            <span onClick={handleCloseResponsiveMenu}>X</span>
            <ul className={styles.responsiveList}>
              <li>
                <a href={links.download.url}>{links.download.name}</a>
              </li>
              <li>
                <a href={links.sharkFest.url}>{links.sharkFest.name}</a>
              </li>
              <li>
                <a>
                  <Accordion
                    title={links.getAcquainted.name}
                    headerContent={links.getAcquainted}
                    variant="simple"
                  />
                </a>
              </li>
              <li>
                <a>
                  <Accordion
                    title={links.getHelp.name}
                    headerContent={links.getHelp}
                    variant="simple"
                  />
                </a>
              </li>
              <li>
                <a>
                  <Accordion
                    title={links.develop.name}
                    headerContent={links.develop}
                    variant="simple"
                  />
                </a>
              </li>
              <li>
                <a href={links.shop.url}>{links.shop.name}</a>
              </li>
              <li>
                <a href={links.members.url}>{links.members.name}</a>
              </li>
              {showDonations ? (
                <li>
                  <a href={links.donate.url}>Donate</a>
                </li>
              ) : null}
            </ul>
          </div>
        ) : null}
      </header>
      {hoverMenuOpen ? (
        <div
          className={styles.hoveredMenu}
          onMouseLeave={() => setHoverMenuOpen(false)}
        >
          <ul>{calculateHoveredMenu()}</ul>
        </div>
      ) : null}
    </nav>
  );
};

export default Header;
