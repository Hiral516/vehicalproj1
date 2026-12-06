
import { useEffect, useState } from "react";

function MyVehicles() {
  const [vehicles, setVehicles] = useState([]);
  const [loading, setLoading] = useState(true);

  const fetchVehicles = async () => {
    try {
      const response = await fetch(
        "http://127.0.0.1:8000/api/vehicles/"
      );

      const data = await response.json();

      if (response.ok && data.success) {
        setVehicles(data.vehicles);
      }
    } catch (error) {
      console.error("Error loading vehicles:", error);
    } finally {
      setLoading(false);
    }
  };


const handleDelete = async (id) => {
  if (!window.confirm("Are you sure you want to delete this vehicle?")) {
    return;
  }

  try {
    const response = await fetch(
      `http://127.0.0.1:8000/api/vehicles/${id}/`,
      {
        method: "DELETE",
      }
    );

    const data = await response.json();

    if (response.ok && data.success) {
      alert("Vehicle deleted successfully!");
      fetchVehicles();
    } else {
      alert(data.message || "Delete failed!");
    }
  } catch (error) {
    console.error(error);
    alert("Server connection failed!");
  }
};


  useEffect(() => {
    fetchVehicles();
  }, []);

  return (
    <div className="container">
      <h1>My Vehicles</h1>

      <a href="/register-vehicle">Add New Vehicle</a>

      {loading ? (
        <p>Loading vehicles...</p>
      ) : (
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>Vehicle Number</th>
              <th>Model</th>
              <th>Type</th>
              <th>Action</th>
            </tr>
          </thead>

          <tbody>
            {vehicles.length > 0 ? (
              vehicles.map((vehicle) => (
                <tr key={vehicle.id}>
                  <td>{vehicle.id}</td>
                  <td>{vehicle.vehicle_number}</td>
                  <td>{vehicle.vehicle_name}</td>
                  <td>{vehicle.vehicle_type}</td>
                  <td>
                    <button>Edit</button>
                    <button onClick={() => handleDelete(vehicle.id)}>
  Delete
</button>
                  </td>
                </tr>
              ))
            ) : (
              <tr>
                <td colSpan="5">No vehicles registered yet.</td>
              </tr>
            )}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default MyVehicles;
