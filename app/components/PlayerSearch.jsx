"use client";


import {
  useState
} from "react";


const API = "http://127.0.0.1:8000";



export default function PlayerSearch({
  onAdd = () => {}
}){


const [name,setName] = useState("");

const [player,setPlayer] = useState(null);

const [loading,setLoading] = useState(false);







const searchPlayer = async()=>{


if(!name.trim())
return;



setLoading(true);



try{


const res = await fetch(

`${API}/player/${encodeURIComponent(name)}`

);



const data = await res.json();



console.log(
"PLAYER RESPONSE:",
data
);



setPlayer(data);



}catch(err){

console.error(
"SEARCH ERROR:",
err
);


}



setLoading(false);



};









const add = ()=>{


console.log(
"ADD BUTTON CLICKED",
player?.handle
);



if(player?.handle){


onAdd(
player.handle
);



}



};









return (


<div>





<div className="flex gap-3 mb-5">


<input

value={name}

onChange={(e)=>setName(e.target.value)}

placeholder="Search player..."

className="flex-1 bg-zinc-800 border border-zinc-700 rounded-lg px-4 py-3"

/>





<button

onClick={searchPlayer}

className="bg-red-600 hover:bg-red-500 px-5 rounded-lg font-semibold"

>

Search

</button>





</div>









{loading && (

<p>

Loading...

</p>

)}









{player && !player.error && (



<div className="bg-zinc-800 rounded-xl p-5">





<div className="flex justify-between items-center">





<div>


<h2 className="text-3xl font-bold">

{player.handle}

</h2>



<p className="text-zinc-400">

{player.real_name}

</p>



</div>







<button

onClick={add}

className="bg-green-600 hover:bg-green-500 px-4 py-2 rounded-lg font-bold"

>

Add

</button>







</div>







<div className="mt-5">


<p>

Team: {player.team}

</p>


<p>

Country: {player.country}

</p>



</div>





</div>



)}






</div>


);


}