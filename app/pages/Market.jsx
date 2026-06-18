import { useEffect, useState } from "react";
import PlayerCard from "../components/PlayerCard";
import PlayerCompare from "../components/PlayerCompare";
import MarketFilters from "../components/MarketFilters";


const API = "http://localhost:8000";


export default function Market(){

const [players,setPlayers] = useState([]);

const [filtered,setFiltered] = useState([]);

const [search,setSearch] = useState("");

const [filters,setFilters] = useState({
role:"all",
team:"all"
});


const [compare,setCompare] = useState([]);



useEffect(()=>{

loadPlayers();

},[]);



useEffect(()=>{


let result = [...players];



if(search){

result = result.filter(player=>

player.handle
?.toLowerCase()
.includes(
search.toLowerCase()
)

);

}



if(filters.role !== "all"){

result=result.filter(player=>

player.role === filters.role

);

}



if(filters.team !== "all"){

result=result.filter(player=>

player.team === filters.team

);

}



setFiltered(result);


},[players,search,filters]);





const loadPlayers = async()=>{


try{


const res = await fetch(
`${API}/team_builder/players/`
);


const data = await res.json();


setPlayers(data);


}catch(err){

console.error(err);

}


};






const addCompare=(player)=>{


if(compare.length>=2)
return;


if(compare.find(
p=>p.player_id===player.player_id
))
return;


setCompare([
...compare,
player
]);


};





return (

<div className="min-h-screen bg-zinc-950 text-white p-8">


<h1 className="text-5xl font-black mb-8">
TRANSFER MARKET
</h1>



<input

className="w-full bg-zinc-900 border border-zinc-700 rounded-lg px-4 py-3 mb-6"

placeholder="Search players..."

value={search}

onChange={(e)=>setSearch(e.target.value)}

/>





<MarketFilters

players={players}

filters={filters}

setFilters={setFilters}

/>





<PlayerCompare

players={compare}

/>






<div className="grid grid-cols-1 md:grid-cols-3 gap-5 mt-8">


{filtered.map(player=>(


<PlayerCard

key={player.player_id}

player={player}

onCompare={addCompare}

/>


))}


</div>


</div>


);


}