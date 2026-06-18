"use client";


import {
  useEffect,
  useState
} from "react";


import Link from "next/link";



const API = "http://127.0.0.1:8000";



type Match = {
  match_id: number;

  team1: {
    name: string;
    id: number;
    country: string;
    score: number | null;
  };

  team2: {
    name: string;
    id: number;
    country: string;
    score: number | null;
  };

  event_phase: string;

  event: { name: string } | string;

  time: string;

  status: string;

  date: string;
};





export default function Home(){


const [tab,setTab] = useState("live");


const [live,setLive] = useState<Match[]>([]);

const [upcoming,setUpcoming] = useState<Match[]>([]);

const [completed,setCompleted] = useState<Match[]>([]);







useEffect(()=>{

loadMatches();

},[]);







const loadMatches = async()=>{


try{


const [
liveRes,
upcomingRes,
completedRes
] = await Promise.all([


fetch(`${API}/matches/live`),

fetch(`${API}/matches/upcoming`),

fetch(`${API}/matches/completed`)


]);





const liveData = await liveRes.json();

const upcomingData = await upcomingRes.json();

const completedData = await completedRes.json();





setLive(

Array.isArray(liveData)

?

liveData

:

liveData.matches || []

);




setUpcoming(

Array.isArray(upcomingData)

?

upcomingData

:

upcomingData.matches || []

);




setCompleted(

Array.isArray(completedData)

?

completedData

:

completedData.matches || []

);



}catch(err){

console.error(err);

}


};







let matches: Match[] = [];



if(tab==="live"){

matches = live;

}


if(tab==="upcoming"){

matches = upcoming;

}


if(tab==="completed"){

matches = completed;

}








return (


<div className="min-h-screen bg-zinc-950 text-white p-8">



<div className="max-w-7xl mx-auto">






<h1 className="text-6xl font-black">

VALOR-MARKET

</h1>



<p className="text-zinc-400 mt-2">

Valorant esports intelligence platform

</p>









<div className="grid md:grid-cols-2 gap-6 mt-8">





<Link href="/market">


<div className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 hover:border-red-500">


<h2 className="text-3xl font-bold">

Transfer Market

</h2>


<p className="text-zinc-400 mt-2">

Player valuations, contracts and analytics

</p>


</div>


</Link>







<Link href="/builder">


<div className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 hover:border-green-500">


<h2 className="text-3xl font-bold">

Team Builder

</h2>


<p className="text-zinc-400 mt-2">

Create and analyze rosters

</p>


</div>


</Link>





</div>









<div className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 mt-10">





<h2 className="text-3xl font-bold mb-5">

Matches

</h2>







<div className="flex gap-3 mb-6">





<button

onClick={()=>setTab("live")}

className={`px-5 py-2 rounded-lg ${
tab==="live"
?
"bg-red-600"
:
"bg-zinc-800"
}`}

>

🔴 Live Games

</button>







<button

onClick={()=>setTab("upcoming")}

className={`px-5 py-2 rounded-lg ${
tab==="upcoming"
?
"bg-blue-600"
:
"bg-zinc-800"
}`}

>

Upcoming

</button>







<button

onClick={()=>setTab("completed")}

className={`px-5 py-2 rounded-lg ${
tab==="completed"
?
"bg-green-600"
:
"bg-zinc-800"
}`}

>

Completed

</button>







</div>









<div className="grid md:grid-cols-3 gap-4">





{
matches.length === 0 && (

<p className="text-zinc-500">

No matches available

</p>

)

}







{
matches.slice(0,12).map((match, index)=>(


<div

key={match.match_id ?? index}

className="bg-zinc-950 border border-zinc-800 rounded-xl p-5"

>




<p className="text-zinc-400 text-sm mb-2">

{typeof match.event === "string" ? match.event : match.event?.name || "Valorant Match"}

</p>





<h3 className="font-bold text-lg">

{match.team1?.name || "TBD"}

</h3>





<div className="px-4 text-center">

  {match.status === "completed" ? (

    <>

      <p className="text-xl font-black text-white">

        {match.team1.score}

        -

        {match.team2.score}

      </p>


      <p className="text-xs text-green-400 uppercase">

        Final

      </p>

    </>


  ) : (


    <>

      <p className="text-zinc-500 font-bold">

        VS

      </p>


      <p className="text-xs text-yellow-400 uppercase">

        {match.time}

      </p>


    </>


  )}

</div>





<h3 className="font-bold text-lg">

{match.team2?.name || "TBD"}

</h3>





{
tab==="live" && (

<p className="text-red-400 mt-3">

LIVE NOW

</p>

)

}





</div>


))

}





</div>





</div>








</div>


</div>


);


}