import {useState} from "react";
import {getPlayer} from "../lib/api";
import PlayerCard from "../components/PlayerCard";


export default function Players(){


const [name,setName] = useState("");

const [player,setPlayer] = useState(null);



async function search(){


    const data = await getPlayer(name);


    setPlayer(data);


}



return (

<div className="p-10">


<h1 className="text-3xl font-bold">
Valor Market Players
</h1>


<input

className="border p-2 mt-5"

placeholder="Search player"

value={name}

onChange={
(e)=>setName(e.target.value)
}

/>


<button

className="ml-3 px-4 py-2 bg-red-500"

onClick={search}

>

Search

</button>



<div className="mt-10">

<PlayerCard player={player}/>

</div>



</div>


)


}