export default function PlayerCompare({
players
}){


if(!players.length)
return null;



return (

<div className="bg-zinc-900 rounded-xl p-5 mt-6">


<h2 className="text-xl font-bold mb-4">
Player Comparison
</h2>




<div className="grid grid-cols-2 gap-5">


{players.map(player=>(


<div

key={player.player_id}

className="bg-zinc-800 p-4 rounded-lg"

>


<h3 className="text-xl font-bold">

{player.handle}

</h3>


<p>
Team: {player.team}
</p>


<p>
Role: {player.role}
</p>



<p className="text-green-400">

${player.Value?.market_value?.toLocaleString()}

</p>


</div>


))}



</div>



</div>


);


}