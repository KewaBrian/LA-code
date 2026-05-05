"""
Queuing Simulation - M/M/1 Server System
Simulates customer arrivals and service times to generate statistics
"""


def get_iat(rn):
    """Get Inter-Arrival Time based on random number"""
    if 0 <= rn <= 19:
        return 1
    if 20 <= rn <= 44:
        return 2
    if 45 <= rn <= 74:
        return 3
    if 75 <= rn <= 89:
        return 4
    if 90 <= rn <= 99:
        return 5
    return 0


def get_st(rn):
    """Get Service Time based on random number"""
    if 0 <= rn <= 9:
        return 1
    if 10 <= rn <= 24:
        return 2
    if 25 <= rn <= 59:
        return 3
    if 60 <= rn <= 74:
        return 4
    if 75 <= rn <= 89:
        return 5
    if 90 <= rn <= 99:
        return 6
    return 0


def format_time(minutes):
    """Convert minutes to 1:MM format"""
    return f"1:{minutes:02d}"


def run_simulation():
    """Run the queuing simulation"""
    # Input data
    arrival_rn = [82, 91, 12, 77, 90, 75, 33, 61, 19, 58, 41, 54, 52, 16, 86]
    service_rn = [93, 59, 76, 62, 40, 41, 51, 91, 93, 38, 92, 22, 9, 7, 65]

    num_customers = len(arrival_rn)
    total_simulation_time = 56

    # Initialize tracking lists
    ser_ends = [0] * num_customers
    current_arrival = 0
    prev_end = 0

    # Accumulators
    total_delay = 0
    total_idle = 0
    total_in_queue = 0

    # Simulation results
    results = []

    # Run simulation
    for i in range(num_customers):
        iat = get_iat(arrival_rn[i])
        st = get_st(service_rn[i])
        current_arrival += iat

        # Calculate start time, idle, and delay
        if current_arrival >= prev_end:
            start = current_arrival
            idle = current_arrival - prev_end
            delay = 0
        else:
            start = prev_end
            idle = 0
            delay = start - current_arrival

        end = start + st
        ser_ends[i] = end
        prev_end = end

        # Update totals
        total_idle += idle
        total_delay += delay

        # Count customers in queue
        in_queue = sum(1 for j in range(i) if ser_ends[j] > current_arrival)
        total_in_queue += in_queue

        # Store results
        results.append({
            'no': i + 1,
            'rna': arrival_rn[i],
            'iat': iat,
            'arr_t': current_arrival,
            'rns': service_rn[i],
            'st': st,
            'start': start,
            'end': end,
            'queue': in_queue,
            'idle': idle,
            'delay': delay
        })

    # Calculate final metrics
    utilization = ((total_simulation_time - total_idle) / total_simulation_time) * 100.0
    avg_delay = total_delay / num_customers
    avg_queue = total_in_queue / total_simulation_time

    return results, utilization, avg_delay, avg_queue, total_simulation_time


def write_results_to_file(results, utilization, avg_delay, avg_queue, total_sim_time, filename="simulation_results.txt"):
    """Write simulation results to file"""
    try:
        with open(filename, "w") as out_file:
            # Write header
            header = f"{'No':<4}{'RNA':<5}{'IAT':<4}{'ArrT':<10}{'RNS':<5}{'ST':<4}{'Start':<10}{'End':<10}{'Queue':<7}{'Idle':<7}{'Delay':<7}"
            out_file.write(header + "\n")
            out_file.write("-" * 84 + "\n")

            # Write each row
            for row in results:
                line = (f"{row['no']:<4}{row['rna']:<5}{row['iat']:<4}{format_time(row['arr_t']):<10}"
                        f"{row['rns']:<5}{row['st']:<4}{format_time(row['start']):<10}{format_time(row['end']):<10}"
                        f"{row['queue']:<7}{row['idle']:<7}{row['delay']:<7}\n")
                out_file.write(line)

            # Write final calculations
            out_file.write(f"\n--- Final Calculations (T={total_sim_time}) ---\n")
            out_file.write(f"1. Server Utilization Rate: {utilization:.2f}%\n")
            out_file.write(f"2. Average Delay in Queue: {avg_delay:.2f} minutes\n")
            out_file.write(f"3. Average No. of Customers Queuing: {avg_queue:.2f} customers\n")

        return True
    except IOError as e:
        print(f"Error writing to file: {e}")
        return False


def print_results(results, utilization, avg_delay, avg_queue, total_sim_time):
    """Print simulation results to console"""
    # Print header
    header = f"{'No':<4}{'RNA':<5}{'IAT':<4}{'ArrT':<10}{'RNS':<5}{'ST':<4}{'Start':<10}{'End':<10}{'Queue':<7}{'Idle':<7}{'Delay':<7}"
    print(header)
    print("-" * 84)

    # Print each row
    for row in results:
        line = (f"{row['no']:<4}{row['rna']:<5}{row['iat']:<4}{format_time(row['arr_t']):<10}"
                f"{row['rns']:<5}{row['st']:<4}{format_time(row['start']):<10}{format_time(row['end']):<10}"
                f"{row['queue']:<7}{row['idle']:<7}{row['delay']:<7}")
        print(line)

    # Print final calculations
    print(f"\n--- Final Calculations (T={total_sim_time}) ---")
    print(f"1. Server Utilization Rate: {utilization:.2f}%")
    print(f"2. Average Delay in Queue: {avg_delay:.2f} minutes")
    print(f"3. Average No. of Customers Queuing: {avg_queue:.2f} customers")


def main():
    """Main function"""
    print("Running Queuing Simulation...\n")

    # Run simulation
    results, utilization, avg_delay, avg_queue, total_sim_time = run_simulation()

    # Print to console
    print_results(results, utilization, avg_delay, avg_queue, total_sim_time)

    # Write to file
    print("\n" + "=" * 84)
    if write_results_to_file(results, utilization, avg_delay, avg_queue, total_sim_time):
        print("Success! Results have been saved to 'simulation_results.txt'.")
    else:
        print("Error: Could not write results to file.")


if __name__ == "__main__":
    main()
