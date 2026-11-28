"""Exponent audit for blockwise multivector Waldschmidt construction."""


def audit(t0=1.2, t1=0.5, u=1.3, epsilon=0.02):
    full_dimension = t0 + t1
    loss_dimension = 2 * u - 1
    minimum_block_width = loss_dimension - t0
    chosen_block_width = minimum_block_width + epsilon
    block_count = t1 - chosen_block_width
    block_dimension = t0 + chosen_block_width
    total_relative_loss = loss_dimension + block_count
    return {
        "full_dimension_exponent": full_dimension,
        "loss_per_block_exponent": loss_dimension,
        "minimum_block_width_exponent": minimum_block_width,
        "chosen_block_width_exponent": chosen_block_width,
        "block_count_exponent": block_count,
        "block_dimension_exponent": block_dimension,
        "summed_loss_exponent": total_relative_loss,
        "strict_total_margin": full_dimension - total_relative_loss,
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value:.6f}")
