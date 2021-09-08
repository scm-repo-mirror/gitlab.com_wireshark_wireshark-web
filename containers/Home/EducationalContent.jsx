import { useEffect, useState } from "react"
import styles from "./Homepage.module.scss"
import Card from "../../components/Card"

const EducationalContent = () => {  
    
    const [cardData, setCardData] = useState([]);

    useEffect(() => {
        fetch("/json/homepageCardData.json")
            .then((resp) => resp.json())
            .then((cardJson) => setCardData(cardJson))
        setCardData()
    }, [])

    const renderCards = () => {
        return cardData?.map((cardInfo, index) => {
            return (
                <Card key={index} title={cardInfo.title} subtitle={cardInfo.subtitle} imgUrl={cardInfo.imgUrl} link={cardInfo.link} videoUrl={cardInfo.videoUrl} />
            )
        })
    }

    return (
        <section id={styles.educationalContent}>
            <div className={styles.cardsContainer}>
                {renderCards()}
            </div>
        </section>
    )
}

export default EducationalContent