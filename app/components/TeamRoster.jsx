"use client";

export default function TeamRoster({
  roster = [],
  onRemove
}) {


  const players = Array.isArray(roster)
    ? roster
    : roster.players || [];



  return (

    <div>


      <table className="w-full">


        <thead>

          <tr className="border-b border-zinc-700">

            <th className="text-left p-3">
              Player
            </th>


            <th className="text-left p-3">
              Team
            </th>


            <th className="text-left p-3">
              Role
            </th>


            <th className="text-left p-3">
              Value
            </th>


            <th className="text-left p-3">
              Action
            </th>


          </tr>


        </thead>




        <tbody>


          {players.map((player)=>(


            <tr

              key={
                player.player_id ||
                player.id
              }

              className="border-b border-zinc-800"

            >


              <td className="p-3 font-bold">

                {
                  player.name ||
                  player.handle
                }

              </td>



              <td className="p-3">

                {
                  player.team ||
                  "Free Agent"
                }

              </td>




              <td className="p-3">

                {
                  player.role ||
                  player.roles ||
                  "Unknown"
                }

              </td>





              <td className="p-3 text-green-400">

                $
                {
                  player.valuation ||
                  player.market_value ||
                  0
                }

              </td>





              <td className="p-3">


                <button

                  onClick={()=>
                    onRemove(
                      player.player_id ||
                      player.id
                    )
                  }

                  className="bg-red-600 hover:bg-red-500 px-3 py-1 rounded"

                >

                  Delete

                </button>


              </td>




            </tr>


          ))}



        </tbody>


      </table>



    </div>


  );

}