"use client";

import { useEffect, useState } from "react";


const API = "http://127.0.0.1:8000";


type Match = {
  id?: number;
  name?: string;
  teams?: {
    name?: string;
  }[];
  event?: {
    name?: string;
  };
};


export default function LiveMatchesStrip(){


const [matches,setMatches] = useState<Match[]>([]);



useEffect(()=>{


async function loadMatches(){

try{


const res = await fetch(
`${API}/matches/live`
);


const data = await res.json();


setMatches(data.slice(0,5));


}catch(err){

console.error(err);

}


}


loadMatches();


const interval = setInterval(
loadMatches,
30000
);


return ()=>clearInterval(interval);


},[]);





return (

<div className="
flex
items-center
gap-3
overflow-hidden
max-w-xl
">


{
matches.length === 0 && (

<p className="
text-zinc-500
text-sm
">

No live matches

</p>

)


}




{
matches.map((match,index)=>(


<div
key={index}
className="
bg-zinc-900
border
border-zinc-800
rounded-lg
px-4
py-2
min-w-[180px]
"
>


<p className="
text-xs
text-red-500
font-bold
uppercase
">

LIVE

</p>


<p className="
text-sm
font-bold
truncate
">

{
match.teams?.map(
t=>t.name
).join(" vs ")
}


</p>



<p className="
text-xs
text-zinc-500
truncate
">

{match.event?.name}

</p>



</div>


))


}



</div>


);


}