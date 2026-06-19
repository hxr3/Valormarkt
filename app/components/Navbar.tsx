"use client";


import Link from "next/link";

import Image from "next/image";

import LiveMatchesStrip from "./LiveMatchesStrip";



export default function Navbar(){


return (


<nav className="
h-20
bg-zinc-950
border-b
border-zinc-800
flex
items-center
justify-between
px-6
">


{/* LEFT SIDE */}

<div className="
flex
items-center
gap-6
">


<Link href="/">


<Image

src="/logo.png"

width={45}

height={45}

alt="Valor Market"

/>


</Link>



<div className="
flex
gap-5
text-zinc-300
font-bold
">


<Link href="/">
Home
</Link>


<Link href="/market">
Market
</Link>


<Link href="/builder">
Builder
</Link>


</div>


</div>





{/* RIGHT SIDE */}

<LiveMatchesStrip />



</nav>


);


}