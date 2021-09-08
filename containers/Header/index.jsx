import { useContext } from "react"
import { DonationsEnabledContext } from "../../pages/_app"
import styles from "./Header.module.scss"
import Link from 'next/link'
import Image from 'next/image'
import { useState } from "react"
import links from "./links"


const Header = () => {
    const showDonations = useContext(DonationsEnabledContext)
    
    const [responsiveMenuOpen, setResponsiveMenuOpen] = useState(false);
    const [responsiveSubMenuOpen, setResponsiveSubMenuOpen] = useState(false);
    const [hoverMenuOpen, setHoverMenuOpen] = useState(false);
    const [hoveredElementText, setHoveredElementText] = useState({});

    const handleHamburgerClick = () => {
        setResponsiveMenuOpen(true);
    }

    const handleCloseResponsiveMenu = () => {
        setResponsiveMenuOpen(false);
    }

    const onHoverAndClickMain = (e) => {
        setHoverMenuOpen(true);
        setHoveredElementText(e.target.text)
    }
    
    const calculateHoveredMenu = () => {
        if (hoveredElementText === "Get Acquainted") {
            return renderSubMenu(links.getAcquainted.subLinks)
        } else if (hoveredElementText === "Get Help") {
            return renderSubMenu(links.getHelp.subLinks)
        } else if (hoveredElementText === "Develop") {
            return renderSubMenu(links.develop.subLinks)
        }
    }

    const renderSubMenu = (subLinks) => {
        return subLinks.map(link => {
            return (
                <li>
                    <Link href={link.url}><a>{link.name}</a></Link>
                </li>
            )
        })
    }

    return (
        <nav className={styles.mainNav}>
            <header className={styles.header}>
                <div className={styles.headerWrapper}>
                    <Link href="/">
                        <a>
                            <Image alt="Wireshark logo" src="/wireshark-logo.png" height="40px" width="150px" />
                        </a>
                    </Link>
                    <ul>
                        <li><Link href={links.download.url}><a>{links.download.name}</a></Link></li>
                        <li><Link href={links.sharkFest.url}><a>{links.sharkFest.name}</a></Link></li>
                        <li><Link href="#"><a onClick={onHoverAndClickMain} onMouseEnter={onHoverAndClickMain}>{links.getAcquainted.name}<img src="icons/angle-arrow-down.svg" alt="Angle arrow down" /></a></Link></li>
                        <li><Link href="#"><a onClick={onHoverAndClickMain} onMouseEnter={onHoverAndClickMain}>{links.getHelp.name}<img src="icons/angle-arrow-down.svg" alt="Angle arrow down" /></a></Link></li>
                        <li><Link href="#"><a onClick={onHoverAndClickMain} onMouseEnter={onHoverAndClickMain}>{links.develop.name}<img src="icons/angle-arrow-down.svg" alt="Angle arrow down" /></a></Link></li>
                    </ul>
                    {showDonations ? <button type="button" className={styles.donateButton}>Donate</button> : null}
                    <img onClick={handleHamburgerClick} className={styles.headerHamburger} alt="Hamburger icon for responsive menu" src="/icons/hamburger.svg" />
                </div>
                {responsiveMenuOpen ? 
                    <div className={styles.responsiveHeader}>
                        <span onClick={handleCloseResponsiveMenu}>X</span>
                        <ul>
                            <li><Link href={links.download.url}><a>{links.download.name}</a></Link></li>
                            <li><Link href={links.sharkFest.url}><a>{links.sharkFest.name}</a></Link></li>
                            <li><Link href="#"><a>{links.getAcquainted.name}<img src="icons/angle-down-white.png" alt="Angle arrow down" /></a></Link></li>
                            <li><Link href="#"><a>{links.getHelp.name}<img src="icons/angle-down-white.png" alt="Angle arrow down" /></a></Link></li>
                            <li><Link href="#"><a>{links.develop.name}<img src="icons/angle-down-white.png" alt="Angle arrow down" /></a></Link></li>
                        </ul>
                    </div>
                    : null 
                }
            </header>
            {hoverMenuOpen ? 
                <div className={styles.hoveredMenu} onMouseLeave={() => setHoverMenuOpen(false)}>
                    <ul>
                        {calculateHoveredMenu()}
                    </ul>
                </div>
                : null
            }
        </nav>
    )
}

export default Header