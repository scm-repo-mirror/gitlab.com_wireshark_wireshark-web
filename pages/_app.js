import { createContext } from 'react';
import "/styles/global.scss"
import Header from "../containers/Header"
import Footer from "../containers/Footer" 

export const DonationsEnabledContext = createContext();

const MyApp = ({ Component, pageProps }) => {
    return (
        <div className="site-container">
            <DonationsEnabledContext.Provider value={true}>
                <Header />
                <div className="page-content">
                    <Component {...pageProps} />
                </div>
                <Footer />
            </DonationsEnabledContext.Provider>
        </div>
    )
}

export default MyApp