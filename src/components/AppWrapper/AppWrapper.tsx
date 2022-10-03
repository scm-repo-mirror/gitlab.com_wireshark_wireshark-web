import { FunctionComponent, createContext } from "preact";
import Header from "../Header/Header";
import Footer from "../Footer/Footer";

export const DonationsEnabledContext = createContext<boolean>(true);

const AppWrapper: FunctionComponent = ({ children }) => {
  return (
    <DonationsEnabledContext.Provider children={children} value={true}>
        <Header />
        {children}
        <Footer />
    </DonationsEnabledContext.Provider>
  );
};

export default AppWrapper;
