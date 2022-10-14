import { useContext } from "preact/hooks";
import { DonationsEnabledContext } from "../AppWrapper/AppWrapper";
import MainLanding from "./MainLanding";
import EducationalContent from "./EducationalContent";
import AboutSection from "./AboutSection";
import DonationSection from "./DonationSection";
import DownloadSection from "./DownloadSection";
import SponsorSection from "./SponsorSection";

const Homepage: preact.FunctionComponent = () => {
  const showDonations = useContext(DonationsEnabledContext);

  return (
    <>
      <MainLanding />
      <EducationalContent />
      <SponsorSection />
      {showDonations ? <DonationSection fromHomepage={true} /> : null}
      <AboutSection />
      <DownloadSection />
    </>
  );
};

export default Homepage;
