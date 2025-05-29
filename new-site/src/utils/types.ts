export interface HeaderDropdownProps {
  headerTitles: {
    name: string;
    url?: string;
    subLinks?: {
      name: string;
      url?: string;
    }[]
  }[];
}

export interface SponsorLink {
    url: string;
    name: string;
    imgPath: string;
    sponsorshipLevel?: string;
}

export enum MEMBERSHIP_LEVELS {
  PLATINUM = "platinum",
  GOLD = "gold",
  SILVER = "silver"
}