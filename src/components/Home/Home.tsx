import { useContext, useEffect } from "preact/hooks";
import { DonationsEnabledContext } from "../AppWrapper/AppWrapper";
import MainLanding from "./MainLanding";
import EducationalContent from "./EducationalContent";
import AboutSection from "./AboutSection";
import DonationSection from "./DonationSection";

const Homepage: preact.FunctionComponent = () => {
  const showDonations = useContext(DonationsEnabledContext);

  return (
    <>
      <MainLanding />
      <EducationalContent />
      {showDonations ? <DonationSection /> : null}
      <AboutSection />
    </>
  );
};

export default Homepage;
