import Head from 'next/head'
import * as Homepage from "../containers/Home" 

export default function Home() {
  return (
    <div className="container">
      <Head>
        <title>Wireshark • Go Deep </title>
        <link rel="icon" href="/favicon.ico" />

        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
        <link href="https://fonts.googleapis.com/css2?family=Lora&display=swap" rel="stylesheet" /> 
        <link href="https://fonts.googleapis.com/css2?family=Lato:wght@100;300;400;900&family=Roboto&display=swap" rel="stylesheet" /> 

      </Head>
      <main>
        <Homepage.default />
      </main>
    </div>
  )
}
