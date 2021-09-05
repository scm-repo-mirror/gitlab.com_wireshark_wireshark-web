import * as MainLanding from "./MainLanding" 
import * as EducationalContent from "./EducationalContent";
import * as AboutSection from "./AboutSection";

const Homepage = () => {
    return (
        <>
            <MainLanding.default />
            <EducationalContent.default />
            <AboutSection.default />
        </>
    )
}

export default Homepage