import type { Metadata } from "next";
import "./globals.css";

import { Oswald, Roboto_Condensed } from "next/font/google";

import Navbar from "./components/Navbar";



const oswald = Oswald({

  subsets: ["latin"],

  weight: [
    "400",
    "500",
    "600",
    "700"
  ],

  variable: "--font-oswald",

});



const robotoCondensed = Roboto_Condensed({

  subsets: ["latin"],

  weight: [
    "300",
    "400",
    "500",
    "700"
  ],

  variable: "--font-roboto",

});





export const metadata: Metadata = {

  title: "VALOR-MARKET",

  description: "Valorant Transfer Market"

};





export default function RootLayout({

  children,

}: {

  children: React.ReactNode;

}) {



  return (


    <html lang="en">


      <body

        className={`
          min-h-screen
          ${oswald.variable}
          ${robotoCondensed.variable}
        `}

      >


        <Navbar />


        {children}


      </body>


    </html>


  );


}