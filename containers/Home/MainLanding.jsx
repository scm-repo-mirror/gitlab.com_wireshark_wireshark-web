import styles from "./Homepage.module.scss"
import Image from 'next/image'
import Link from 'next/link'

const MainLanding = () => {
    return (
        <section id={styles.mainLanding}>
            <div className={styles.mainWrapper}>
                <div className={styles.leftSide}>
                    <Link href="#">
                        <a>
                            <Image 
                                src="/icons/wireshark-fin.png"
                                alt="Wireshark fin"
                                width="30px"
                                height="30px"
                            />
                            <h2>Download Wireshark Now</h2>
                            <img
                                src="/icons/right-arrow-blue.png"
                                alt="Right arrow"
                                width="25px"
                                height="14px"
                                className={styles.rightArrow}
                            />
                        </a>
                    </Link>
                    <h1>The world's most popular network protocol analyzer</h1>
                    <h3>Get started with Wireshark today and see why it is the standard across many commercial and non-profit enterprises.</h3>
                    <button className="primary-button">
                        Get started
                    </button>
                </div>
                <div className={styles.rightSide}>
                    <img src="/img/wireshark.png" alt="Wireshark home screen" />
                </div>
            </div>
        </section>
    )
}

export default MainLanding