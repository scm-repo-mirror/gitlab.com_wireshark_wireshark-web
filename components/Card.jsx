import styles from "./Components.module.scss"

const Card = ({ title, subtitle, imgUrl, link, videoUrl }) => {

    const renderVideoEmbed = () => {
        return (
            <div>
                <iframe src={videoUrl} allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture" allowfullscreen="" width="100%" height="339px" frameborder="0"></iframe>
            </div>
        )
    }

    return (
        <div className={styles.cardWrapper}>
            <a href={link} target="_blank">
                <div className={styles.imgSection}>
                    {imgUrl ? <img src={imgUrl} /> : renderVideoEmbed() }
                </div>
                <div className={styles.cardContent}>
                    <h3>{title}</h3>
                    <p>{subtitle}</p>
                </div>
            </a>
    </div>
    )
}

export default Card