import styles from "./Homepage.module.scss"
import Image from 'next/image'

const MainLanding = () => {
    return (
        <section id={styles.mainLanding}>
            <div>
                <div className={styles.leftSide}>
                    <Image 
                        src="/icons/wireshark-fin.png"
                        alt="Wireshark fin"
                        width="30px"
                        height="30px"
                    />
                    <h1>Download Wireshark Now</h1>
                    <Image
                        src="/icons/right-arrow.svg"
                        alt="Right arrow"
                        width="45px"
                        height="25px"
                    />
                </div>
            </div>
        </section>
    )
}

export default MainLanding