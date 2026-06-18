import { Link } from "react-router-dom";


export default function PlayerCard({
player,
onCompare
}){


return (

<div className="bg-zinc-900 border border-zinc-800 rounded-xl p-5">


<div className="flex justify-between">


<div>

<h2 className="text-2xl font-bold">

{player.handle}

</h2>


<p className="text-zinc-400">

{player.team}

</p>


</div>



<div className="text-green-400 font-bold">

${player.Value?.market_value?.toLocaleString()}

</div>



</div>





<div className="mt-4 space-y-1">


<p>
Role: {player.role}
</p>


<p>
Country: {player.country}
</p>


</div>





<div className="flex gap-3 mt-5">


<Link

to={`/player/${player.handle}`}

className="bg-blue-600 px-4 py-2 rounded-lg"

>

Profile

</Link>




<button

onClick={()=>onCompare(player)}

className="bg-red-600 px-4 py-2 rounded-lg"

>

Compare

</button>



</div>




</div>

);


}