import React from "react";
import { FaSearch } from "react-icons/fa";

const SearchBar = ({
    value,
    onChange,
    placeholder = "Search...",
}) => {

    return (

        <div
            className="search-bar"
        >

            <FaSearch
                className="search-icon"
            />

            <input
                type="text"
                value={value}
                placeholder={placeholder}
                onChange={onChange}
                className="search-input"
            />

        </div>

    );

};

export default SearchBar;