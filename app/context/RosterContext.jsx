import { createContext, useContext, useState } from "react";

const RosterContext = createContext();

export function RosterProvider({ children }) {
const [refreshKey, setRefreshKey] = useState(0);

const refreshRoster = () => {
setRefreshKey((prev) => prev + 1);
};

return (
<RosterContext.Provider
value={{
refreshKey,
refreshRoster,
}}
>
{children}
</RosterContext.Provider>
);
}

export function useRoster() {
return useContext(RosterContext);
}
