import styles from "./Header.module.scss"
import Link from 'next/link'
import Image from 'next/image'
import { useState } from "react"

const links = {
    link1: "SharkFest",
    link2: "Get Acquainted",
    link3: "Get Help",
    link4: "Develop"
}

const Header = () => {

    const [responsiveMenuOpen, setResponsiveMenuOpen] = useState(false);

    const handleHamburgerClick = () => {
        setResponsiveMenuOpen(true);
    }

    const handleCloseResponsiveMenu = () => {
        setResponsiveMenuOpen(false);
    }

    return (
        <header className={styles.header}>
            <div className={styles.headerWrapper}>
                <Link href="/">
                    <a>
                        <Image alt="Wireshark logo" src="/wireshark-logo.png" height="40px" width="150px" />
                    </a>
                </Link>
                <ul>
                    <li><Link href="#"><a>{links.link1}</a></Link></li>
                    <li><Link href="#"><a>{links.link2}<img src="icons/angle-arrow-down.svg" alt="Angle arrow down" /></a></Link></li>
                    <li><Link href="#"><a>{links.link3}<img src="icons/angle-arrow-down.svg" alt="Angle arrow down" /></a></Link></li>
                    <li><Link href="#"><a>{links.link4}<img src="icons/angle-arrow-down.svg" alt="Angle arrow down" /></a></Link></li>
                </ul>
                <button type="button" className={styles.donateButton}>Donate</button>
                <img onClick={handleHamburgerClick} className={styles.headerHamburger} alt="Hamburger icon for responsive menu" src="/icons/hamburger.svg" />
            </div>
            {responsiveMenuOpen && 
                <div className={styles.responsiveHeader}>
                    <span onClick={handleCloseResponsiveMenu}>X</span>
                    <ul>
                        <li><Link href="#"><a>{links.link1}</a></Link></li>
                        <li><Link href="#"><a>{links.link2}<img src="icons/angle-down-white.png" alt="Angle arrow down" /></a></Link></li>
                        <li><Link href="#"><a>{links.link3}<img src="icons/angle-down-white.png" alt="Angle arrow down" /></a></Link></li>
                        <li><Link href="#"><a>{links.link4}<img src="icons/angle-down-white.png" alt="Angle arrow down" /></a></Link></li>
                    </ul>
                </div>
            }
        </header>
    )
}

export default Header