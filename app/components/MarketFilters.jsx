export default function MarketFilters({
players,
filters,
setFilters
}){


const teams=[

"all",

...new Set(
players.map(p=>p.team)
)

];



const roles=[

"all",

...new Set(
players.map(p=>p.role)
)

];





return (

<div className="flex gap-4 mb-6">



<select

className="bg-zinc-900 p-3 rounded"

value={filters.role}

onChange={
e=>setFilters({
...filters,
role:e.target.value
})
}

>


{roles.map(role=>(

<option key={role}>
{role}
</option>

))}


</select>





<select

className="bg-zinc-900 p-3 rounded"

value={filters.team}

onChange={
e=>setFilters({
...filters,
team:e.target.value
})
}

>


{teams.map(team=>(

<option key={team}>
{team}
</option>

))}


</select>



</div>


);


}