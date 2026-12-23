from torchvision import datasets
from pathlib import Path


def main():
    # Keep downloads and images next to this script, regardless of where it runs.
    base_dir = Path(__file__).resolve().parent

    for split, is_training in (("training", True), ("testing", False)):
        mnist = datasets.MNIST(
            root=str(base_dir / "mnist_data"),
            train=is_training,
            download=True,
        )

        output_dir = base_dir / "png_images" / split
        for digit in range(10):
            (output_dir / str(digit)).mkdir(parents=True, exist_ok=True)

        for i, (img, label) in enumerate(mnist):
            img.save(output_dir / str(label) / f"{label}_{i}.png")

        print(f"Saved {len(mnist)} {split} images to {output_dir}")


if __name__ == "__main__":
    main()
