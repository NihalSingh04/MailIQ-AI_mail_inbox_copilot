import { useState } from "react";

import { syncInbox } from "../services/inboxService";

export function useInbox() {

    const [syncing, setSyncing] = useState(false);

    const [indexed, setIndexed] = useState(false);

    const [stats, setStats] = useState(null);

    async function sync() {

        try {

            setSyncing(true);

            const result = await syncInbox();

            setIndexed(true);

            setStats(result);

        }

        finally {

            setSyncing(false);

        }

    }

    return {

        syncing,

        indexed,

        stats,

        sync,

    };

}