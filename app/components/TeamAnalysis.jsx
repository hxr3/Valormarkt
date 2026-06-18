export default function TeamAnalysis({
  analysis
}) {


if(!analysis){
return <p>Loading...</p>
}



return (

<div className="space-y-4">


<div>

<div className="text-zinc-500 text-sm">
Team Rating
</div>


<div className="text-4xl font-bold text-green-400">

{(analysis.team_rating * 100).toFixed(1)}

</div>


</div>




<div>

<div className="text-zinc-500 text-sm">
Budget Used
</div>


<div>
${analysis.budget_used?.toLocaleString()}
</div>


</div>




<div>

<div className="text-zinc-500 text-sm">
Remaining
</div>


<div>
${analysis.budget_remaining?.toLocaleString()}
</div>


</div>





<div>


<h3 className="text-zinc-500 text-sm mb-2">
Composition
</h3>



<div className="flex flex-wrap gap-2">


{Object.entries(
analysis.agent_roles || {}
).map(([role,count])=>(


<span
key={role}
className="bg-zinc-800 px-3 py-1 rounded-lg"
>

{role}: {count}

</span>


))}


</div>


</div>



</div>


);


}