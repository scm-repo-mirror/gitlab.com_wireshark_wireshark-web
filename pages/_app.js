import "/styles/global.scss"
import * as Header from "../containers/Header" 

const MyApp = ({ Component, pageProps }) => {
    return (
        <div className="site-container">
            <Header.default />
            <div className="page-content">
                <Component {...pageProps} />
            </div>
        </div>
    )
}

export default MyApp