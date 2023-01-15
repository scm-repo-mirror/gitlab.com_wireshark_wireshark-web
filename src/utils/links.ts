const links = {
  download: {
      name: "Download",
      url: "/download.html"
  },
  foundation: {
    name: "Wireshark Foundation",
    url: "https://wiresharkfoundation.org/"
  },
  news: {
    name: "News",
    url: "/news/"
  },
  sharkFest: {
      name: "SharkFest",
      url: "https://sharkfest.wireshark.org"
  },
  sharkFestYouTube: {
    name: "SharkFest YouTube",
    url: "https://www.youtube.com/c/SharkFestWiresharkDeveloperandUserConference"
  },
  shop: {
    name: "Shop",
    url: "/shop/"
  },
  members: {
    name: "Members",
    url: "/members.html"
  },
  donate: {
    name: "Donate",
    url: "/donate/"
  },
  getAcquainted: {
      name: "Get Acquainted",
      subLinks: [
          {
              name: "About",
              url: "/about.html"
          },
          {
              name: "Download",
              url: "/download.html"
          },
          {
              name: "Blog",
              url: "https://blog.wireshark.org/"
          },
          {
              name: "Code of Conduct",
              url: "/code-of-conduct.html"
          }
      ]
  },
  getHelp: {
      name: "Get Help",
      subLinks: [
          {
              name: "Ask a Question",
              url: "https://ask.wireshark.org/"
          },
          {
              name: "FAQs",
              url: "/faq.html"
          },
          {
              name: "Documentation",
              url: "/docs/"
          },
          {
              name: "Mailing Lists",
              url: "/lists/"
          },
          {
              name: "Online Tools",
              url: "/tools/"
          },
          {
              name: "Issue Tracker",
              url: "https://gitlab.com/wireshark/wireshark/-/issues"
          },
          {
              name: "Wiki",
              url: "https://wiki.wireshark.org/"
          },
      ]
  },
  develop: {
      name: "Develop",
      subLinks: [
          {
              name: "Get Involved",
              url: "#"
          },
          {
              name: "Developer's Guide",
              url: "#"
          },
          {
              name: "Browse the Code",
              url: "https://gitlab.com/wireshark/wireshark/-/tree/master"
          },
          {
              name: "Latest Builds",
              url: "#"
          }
      ]
  },
}

export default links

export const stripeRedirects = {
    localSuccess: "http://localhost:3000/thankyou",
    localCancel: "http://localhost:3000/donate",
}

export const paymentLinks = {
    amounts: [
        {
            cost: "$10",
            priceIdMonthly: import.meta.env.PUBLIC_TEN_DOLLAR_PRICE_ID_MONTHLY,
            priceIdOneTime: import.meta.env.PUBLIC_TEN_DOLLAR_PRICE_ID,
        },
        {
            cost: "$20",
            priceIdMonthly: import.meta.env.PUBLIC_TWENTY_DOLLAR_PRICE_ID_MONTHLY,
            priceIdOneTime: import.meta.env.PUBLIC_TWENTY_DOLLAR_PRICE_ID,
        },
        {
            cost: "$50",
            priceIdMonthly: import.meta.env.PUBLIC_FIFTY_DOLLAR_PRICE_ID_MONTHLY,
            priceIdOneTime: import.meta.env.PUBLIC_FIFTY_DOLLAR_PRICE_ID,
        },
        {
            cost: "$100",
            priceIdMonthly: import.meta.env.PUBLIC_HUNDRED_DOLLAR_PRICE_ID_MONTHLY,
            priceIdOneTime: import.meta.env.PUBLIC_HUNDRED_DOLLAR_PRICE_ID,
        },
        {
            cost: "$250",
            priceIdMonthly: import.meta.env.PUBLIC_TWO_FIFTY_DOLLAR_PRICE_ID_MONTHLY,
            priceIdOneTime: import.meta.env.PUBLIC_TWO_FIFTY_DOLLAR_PRICE_ID,
        },
        {
            cost: "$500",
            priceIdMonthly: import.meta.env.PUBLIC_FIVE_HUNDRED_DOLLAR_PRICE_ID_MONTHLY,
            priceIdOneTime: import.meta.env.PUBLIC_FIVE_HUNDRED_DOLLAR_PRICE_ID,
        },
        {
            cost: "$1000",
            priceIdMonthly: import.meta.env.PUBLIC_THOUSAND_DOLLAR_PRICE_ID_MONTHLY,
            priceIdOneTime: import.meta.env.PUBLIC_THOUSAND_DOLLAR_PRICE_ID,
        },
    ],
    custom: {
        name: "Custom",
        url: "https://donate.stripe.com/dR6dSJ71E53x8IUcMM"
    }
}

export const sponsorLinks = [
    {
        url: "https://sysdig.com",
        name: "Sysdig",
        imgPath: "img/sponsors/sysdig-white.png"
    },
    {
        url: "https://scos.nl/",
        name: "SCOS",
        imgPath: "img/sponsors/scos-white.png"
    },
    {
        url: "https://endace.com",
        name: "Endace",
        imgPath: "img/sponsors/endace_big.png"
    },
    {
        url: "https://www.fmad.io/",
        name: "fmadio",
        imgPath: "img/sponsors/fmadio.png"
    }
]