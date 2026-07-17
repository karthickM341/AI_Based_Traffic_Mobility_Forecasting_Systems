import { useState, useEffect } from "react";

const useFetch = (fetchFunction) => {

    const [data, setData] = useState(null);

    const [loading, setLoading] = useState(true);

    const [error, setError] = useState(null);

    useEffect(() => {

        const loadData = async () => {

            try {

                setLoading(true);

                const response = await fetchFunction();

                setData(response);

            }

            catch (err) {

                setError(err);

            }

            finally {

                setLoading(false);

            }

        };

        loadData();

    }, [fetchFunction]);

    return {

        data,

        loading,

        error,

    };

};

export default useFetch;