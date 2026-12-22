import { Inter } from "next/font/google";
const inter = Inter({ subsets: ["latin"] });
export default function Root({ children }) { return <body className={inter.className}>{children}</body>; }
