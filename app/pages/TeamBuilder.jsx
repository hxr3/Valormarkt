"use client";

import { useEffect, useState } from "react";

import PlayerSearch from "../components/PlayerSearch";
import TeamRoster from "../components/TeamRoster";
import TeamAnalysis from "../components/TeamAnalysis";
import AIBuilder from "../components/AIBuilder";


const API = "http://127.0.0.1:8000";



export default function TeamBuilder(){


const [rosterId,setRosterId] = useState(null);

const [roster,setRoster] = useState([]);

const [analysis,setAnalysis] = useState(null);




useEffect(()=>{

createRoster();

},[]);





const createRoster = async()=>{


try{


const res = await fetch(
`${API}/team-builder/create`,
{
method:"POST"
}
);


const data = await res.json();


setRosterId(
data.roster_id
);


loadData(
data.roster_id
);



}catch(err){

console.error(err);

}


};






const loadData = async(id)=>{


try{


const rosterRes = await fetch(

`${API}/team-builder/roster/${id}`

);


const rosterData = await rosterRes.json();


setRoster(
Array.isArray(rosterData)
?
rosterData
:
[]
);




const analysisRes = await fetch(

`${API}/team-builder/analysis/${id}`

);



const analysisData = await analysisRes.json();


setAnalysis(
analysisData
);




}catch(err){

console.error(err);

}


};








const addPlayer = async(name)=>{


if(!rosterId)
return;



try{


await fetch(

`${API}/team-builder/add/${rosterId}/${encodeURIComponent(name)}`,

{
method:"POST"
}

);



loadData(rosterId);



}catch(err){

console.error(err);

}



};








const removePlayer = async(playerId)=>{


try{


await fetch(

`${API}/team-builder/remove/${rosterId}/${playerId}`,

{
method:"DELETE"
}

);



loadData(rosterId);



}catch(err){

console.error(err);

}


};







return (


<div className="min-h-screen bg-zinc-950 text-white">


<div className="max-w-7xl mx-auto p-8">



<h1 className="text-5xl font-black mb-8">

VALOR-MARKET

</h1>





<div className="grid grid-cols-1 lg:grid-cols-3 gap-6">





<div className="lg:col-span-2">


<div className="bg-zinc-900 rounded-xl p-5">


<h2 className="text-xl font-bold mb-4">

Player Search

</h2>



<PlayerSearch

onAdd={addPlayer}

/>



</div>


</div>







<div className="bg-zinc-900 rounded-xl p-5">


<h2 className="text-xl font-bold mb-4">

Team Analysis

</h2>



<TeamAnalysis

analysis={analysis}

/>



</div>





</div>









<div className="bg-zinc-900 rounded-xl p-5 mt-6">


<div className="flex justify-between mb-4">


<h2 className="text-xl font-bold">

Current Roster

</h2>


<span className="text-zinc-500">

{roster.length}/5 Players

</span>


</div>





<TeamRoster

roster={roster}

onRemove={removePlayer}

/>





</div>










<div className="bg-zinc-900 rounded-xl p-5 mt-6">


<h2 className="text-xl font-bold mb-4">

AI Builder

</h2>


<AIBuilder />


</div>







</div>


</div>


);


}