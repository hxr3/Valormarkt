"use client";


import {
  useEffect,
  useState
} from "react";


import PlayerSearch from "./PlayerSearch";
import TeamRoster from "./TeamRoster";
import TeamAnalysis from "./TeamAnalysis";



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

console.error(
"Create roster error:",
err
);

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

rosterData.players || []

);







const analysisRes = await fetch(

`${API}/team-builder/analysis/${id}`

);



const analysisData = await analysisRes.json();



setAnalysis(
analysisData
);



}catch(err){

console.error(
"Load data error:",
err
);


}



};









const addPlayer = async(name)=>{

  console.log("ADDING PLAYER:", name);
  console.log("ROSTER ID:", rosterId);


  if(!rosterId){
    console.log("No roster id");
    return;
  }


  try{


    const res = await fetch(

      `${API}/team-builder/add/${rosterId}/${encodeURIComponent(name)}`,

      {
        method:"POST"
      }

    );



    const data = await res.json();


    console.log("ADD RESPONSE:", data);



    loadData(rosterId);



  }catch(err){

    console.error(
      "ADD ERROR:",
      err
    );

  }


};









const removePlayer = async(playerId)=>{


if(!rosterId)
return;



try{


await fetch(

`${API}/team-builder/remove/${rosterId}/${playerId}`,

{

method:"DELETE"

}

);



loadData(rosterId);



}catch(err){

console.error(
"Remove player error:",
err
);


}



};









return (


<div className="min-h-screen bg-zinc-950 text-white p-8">


<div className="max-w-7xl mx-auto">





<h1 className="text-5xl font-black">

VALOR-MARKET

</h1>



<p className="text-zinc-400 mt-2">

Build your roster, manage budget, and create the strongest Valorant lineup.

</p>









<div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mt-8">






<div className="lg:col-span-2">


<div className="bg-zinc-900 border border-zinc-800 rounded-xl p-5">





<h2 className="text-xl font-bold mb-4">

Player Search

</h2>





<PlayerSearch

onAdd={addPlayer}

/>





</div>


</div>









<div>


<div className="bg-zinc-900 border border-zinc-800 rounded-xl p-5">





<h2 className="text-xl font-bold mb-4">

Team Analysis

</h2>





<TeamAnalysis

analysis={analysis}

/>





</div>


</div>






</div>









<div className="bg-zinc-900 border border-zinc-800 rounded-xl p-5 mt-6">





<div className="flex justify-between items-center mb-4">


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









</div>


</div>



);



}