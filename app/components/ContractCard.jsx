export default function ContractCard({
contract
}){


if(!contract)
return null;



return (

<div className="bg-zinc-900 border border-zinc-800 rounded-xl p-5 mt-6">


<h2 className="text-xl font-bold mb-4">
Contract
</h2>



<div className="space-y-2">


<p>
Salary:
<span className="text-green-400">
 ${contract.salary?.toLocaleString()}/month
</span>
</p>



<p>
Buyout:
<span className="text-green-400">
 ${contract.buyout?.toLocaleString()}
</span>
</p>




<p>
Expires:
{contract.expires}
</p>




<p>
Status:
{contract.status}
</p>



</div>



</div>

);


}  