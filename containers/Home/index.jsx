import { useContext } from "react"
import { DonationsEnabledContext } from "../../pages/_app"
import MainLanding from "./MainLanding" 
import EducationalContent from "./EducationalContent"
import AboutSection from "./AboutSection"
import DonationSection from "./DonationSection"

const Homepage = () => {

    const showDonations = useContext(DonationsEnabledContext)

    return (
        <>
            <MainLanding />
            <EducationalContent />
            {showDonations ? <DonationSection /> : null}
            <AboutSection />
        </>
    )
}

export default Homepage