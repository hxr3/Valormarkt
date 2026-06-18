import PlayerSearch from "../components/PlayerSearch";


export default function Market(){


return (

<div className="min-h-screen bg-zinc-950 text-white p-8">


<div className="max-w-7xl mx-auto">


<h1 className="text-5xl font-black">

Transfer Market

</h1>


<p className="text-zinc-400 mt-2">

Search Valorant players and view their market value.

</p>




<div className="bg-zinc-900 rounded-xl p-6 mt-8">


<PlayerSearch />


</div>



</div>


</div>


);


}