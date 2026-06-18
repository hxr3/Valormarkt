import {useState} from "react";


const API="http://localhost:8000";



export default function AIBuilder(){


const [team,setTeam]=useState(null);



const build=async()=>{


const res=await fetch(

`${API}/team-builder/recommend`,

{
method:"POST"
}

);


setTeam(
await res.json()
);


};





return (

<div className="bg-zinc-900 p-5 rounded-xl">


<h2 className="text-xl font-bold mb-4">

Scout Assistant

</h2>




<button

onClick={build}

className="bg-red-600 px-5 py-3 rounded"

>

Build Best Team

</button>





{team && (


<div className="mt-5">


<p>
Rating:
{team.rating}
</p>


<p>
Budget:
${team.budget.toLocaleString()}
</p>



<h3 className="font-bold mt-4">

Recommended Players

</h3>



{team.players.map(player=>(

<div
key={player.player_id}
className="bg-zinc-800 p-3 mt-2 rounded"
>

{player.handle}

</div>


))}



</div>


)}



</div>

);


}