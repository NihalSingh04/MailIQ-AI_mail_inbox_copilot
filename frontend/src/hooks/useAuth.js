import { useState } from "react";

import { connectGmail } from "../services/authService";

export function useAuth() {

    const [loading, setLoading] = useState(false);

    function login() {

        setLoading(true);

        connectGmail();

    }

    return {

        loading,

        login,

    };

}