#!/usr/bin/env python3
"""
Comprehensive Test Suite for IVM System
Tests all components: coordinates, visualization, and animations
"""

import unittest
import numpy as np
import os
import json
import subprocess
import tempfile
from itertools import product
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from PIL import Image

# Import our modules
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from ivm_package import coordinates as ivm_coordinates
from ivm_package import visualizer as ivm_visualizer
from ivm_package import config as ivm_config

class TestIVMCoordinates(unittest.TestCase):
    """Test the IVM coordinates module"""

    def setUp(self):
        """Set up test fixtures"""
        self.ivm_coords = ivm_coordinates.IVMCoordinates()

    def test_coordinate_import_defers_plotting(self):
        """Coordinate-only work avoids importing the visualization stack."""
        source = Path(__file__).resolve().parents[1] / 'src'
        probe = """
import sys
sys.path.insert(0, sys.argv[1])
loaded = set(sys.modules)

import ivm_package
from ivm_package import IVMCoordinates

assert IVMCoordinates().get_polyhedron('tetrahedron', 4).sphere_count == 35
assert 'ivm_package.visualizer' not in sys.modules
assert not any(name.startswith('matplotlib') for name in set(sys.modules) - loaded)
assert 'IVMVisualizer' in dir(ivm_package)

from ivm_package import IVMVisualizer
from ivm_package.visualizer import IVMVisualizer as implementation

assert IVMVisualizer is implementation
assert ivm_package.IVMVisualizer is implementation
"""
        subprocess.run([sys.executable, '-c', probe, str(source)], check=True)

    def test_polyhedron_initialization(self):
        """Test that polyhedrons are properly initialized"""
        self.assertIn('tetrahedron', self.ivm_coords.polyhedrons)
        self.assertIn('octahedron', self.ivm_coords.polyhedrons)
        self.assertIn('cube', self.ivm_coords.polyhedrons)
        self.assertAlmostEqual(self.ivm_coords.constants['golden_ratio'], (1 + np.sqrt(5)) / 2)

    def test_tetrahedron_coordinates(self):
        """Test tetrahedron coordinate data"""
        tetra_data = self.ivm_coords.get_polyhedron('tetrahedron', 1)

        self.assertEqual(tetra_data.frequency, 1)
        self.assertEqual(tetra_data.sphere_count, 4)
        self.assertEqual(len(tetra_data.coordinates), 4)

        # Check that coordinates are tuples of 3 floats
        for coord in tetra_data.coordinates:
            self.assertIsInstance(coord, tuple)
            self.assertEqual(len(coord), 3)
            for val in coord:
                self.assertIsInstance(val, float)

    def test_coordinate_symmetry(self):
        """Test that tetrahedron coordinates are symmetric"""
        tetra_data = self.ivm_coords.get_polyhedron('tetrahedron', 1)
        coords = tetra_data.coordinates

        # Check that coordinate sums are zero (center of mass at origin)
        coord_sum = np.sum(coords, axis=0)
        np.testing.assert_array_almost_equal(coord_sum, [0, 0, 0], decimal=5)

    def test_get_polyhedron_errors(self):
        """Test error handling for invalid polyhedron requests"""
        with self.assertRaises(ValueError):
            self.ivm_coords.get_polyhedron('invalid_type', 1)

        with self.assertRaises(ValueError):
            self.ivm_coords.get_polyhedron('tetrahedron', 999)

    def test_list_functions(self):
        """Test listing functions"""
        poly_types = self.ivm_coords.list_polyhedrons()
        self.assertIn('tetrahedron', poly_types)
        self.assertIn('cube', poly_types)

        tetra_freqs = self.ivm_coords.list_frequencies('tetrahedron')
        self.assertIn(1, tetra_freqs)
        self.assertIn(2, tetra_freqs)

    def test_first_orientation_is_preserved(self):
        """Section B and Section C tetrahedron datasets remain distinct."""
        first = self.ivm_coords.get_polyhedron('tetrahedron', 1, 'first')
        correct = self.ivm_coords.get_polyhedron('tetrahedron', 1, 'correct')

        self.assertEqual(first.orientation, 'first')
        self.assertEqual(correct.orientation, 'correct')
        self.assertIn((0.5, 0, 0.35355339), first.coordinates)
        self.assertIn((0.353553, 0.353553, 0.353553), correct.coordinates)
        self.assertNotEqual(first.coordinates, correct.coordinates)

    def test_tetrahedral_lattice_sites(self):
        """All nonnegative integer weights summing to f give the f-frequency sites."""
        # Build independent unit-edge frames, including the 1F cases under test.
        h = np.sqrt(2) / 4
        frames = {
            'first': [(0.5, 0, h), (-0.5, 0, h), (0, 0.5, -h), (0, -0.5, -h)],
            'correct': [p for p in product((-h, h), repeat=3) if np.prod(p) > 0],
        }
        for orientation, unit in frames.items():
            for frequency in range(5):
                with self.subTest(orientation=orientation, frequency=frequency):
                    record = self.ivm_coords.get_polyhedron('tetrahedron', frequency, orientation)
                    weights = [w for w in product(range(frequency + 1), repeat=4) if sum(w) == frequency]
                    expected = np.array(weights) @ unit
                    actual = np.array(record.coordinates)
                    self.assertEqual(record.sphere_count, len(expected))
                    # Some Section C entries are recorded to just three decimal places.
                    matches = np.all(np.isclose(actual[:, None, :], expected, rtol=0, atol=5e-4), axis=2)
                    self.assertTrue(np.all(matches.sum(axis=0) == 1), "missing or duplicated site")
                    self.assertTrue(np.all(matches.sum(axis=1) == 1), "unexpected site")

    def test_cube_corners_and_face_centres(self):
        cube = self.ivm_coords.get_polyhedron('cube', 1).coordinates
        a = 0.7071067
        self.assertCountEqual(cube[:8], product((-a, a), repeat=3))
        self.assertCountEqual(cube[8:], self.ivm_coords.get_polyhedron('octahedron', 1).coordinates)
        outer = self.ivm_coords.get_polyhedron('tetrakaidecahedron', 1).coordinates
        self.assertEqual(outer[24:], cube)

    def test_coordinate_copies_match_their_orientation(self):
        root = Path(__file__).resolve().parents[1]
        for filename in ('ivm_coordinates.json', 'ivm_coordinates_organized.json'):
            catalog = json.loads((root / 'configs' / filename).read_text())
            for shape in ('tetrahedron', 'cube', 'tetrakaidecahedron'):
                for key, record in catalog[shape].items():
                    orientation = record['orientation']
                    with self.subTest(catalog=filename, shape=shape, frequency=key):
                        if shape == 'cube' and filename == 'ivm_coordinates_organized.json':
                            # This Section B cube is rotated 45 degrees about the z-axis.
                            self.assertEqual(orientation, 'first')
                            scale = 1 / np.sqrt(2)
                            rotation = np.array([[scale, -scale, 0], [scale, scale, 0], [0, 0, 1]])
                            rotated = np.array(record['coordinates']) @ rotation
                            default = self.ivm_coords.get_polyhedron('cube', 1).coordinates
                            self.assertCountEqual(
                                [tuple(p) for p in np.round(rotated, 5)],
                                [tuple(p) for p in np.round(default, 5)],
                            )
                        else:
                            source = self.ivm_coords.get_polyhedron(shape, int(key), orientation)
                            self.assertEqual(record['coordinates'], [list(p) for p in source.coordinates])
            truncated = catalog['truncated_tetrahedron']['1']
            if truncated['orientation'] == 'first':
                self.assertEqual(truncated['coordinates'], catalog['tetrahedron']['3']['coordinates'][-12:])

    def test_unknown_orientation_raises(self):
        with self.assertRaises(ValueError):
            self.ivm_coords.get_polyhedron('tetrahedron', 1, 'sideways')

    def test_catalog_coordinates_match_sphere_counts(self):
        for poly_type in self.ivm_coords.list_polyhedrons():
            for freq in self.ivm_coords.list_frequencies(poly_type):
                data = self.ivm_coords.get_polyhedron(poly_type, freq)
                self.assertEqual(len(data.coordinates), data.sphere_count, (poly_type, freq))

    def test_import_writes_nothing_to_cwd(self):
        source = Path(__file__).resolve().parents[1] / 'src'
        with tempfile.TemporaryDirectory() as directory:
            probe = [
                sys.executable, '-c',
                'import ivm_package; from ivm_package import IVMCoordinates; '
                'IVMCoordinates().get_polyhedron("tetrahedron", 1, "first")',
                str(source),
            ]
            result = subprocess.run(probe, cwd=directory,
                                    env={**os.environ, 'PYTHONPATH': str(source)},
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_missing_catalog_raises_without_writing(self):
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / 'configs' / 'ivm_coordinates.json'
            with self.assertRaises(FileNotFoundError):
                ivm_config.IVMConfig(config_file=str(missing))
            self.assertFalse(missing.exists())

    def test_shipped_catalogs_match_sphere_counts(self):
        root = Path(__file__).resolve().parents[1]
        for name in ('ivm_coordinates.json', 'ivm_coordinates_organized.json'):
            data = json.loads((root / 'configs' / name).read_text())
            for poly_type, frequencies in data.items():
                for freq, record in frequencies.items():
                    with self.subTest(catalog=name, polyhedron=poly_type, frequency=freq):
                        self.assertEqual(len(record['coordinates']), record['sphere_count'])

    def test_default_catalog_resolves_from_package(self):
        packaged = Path(ivm_config.default_config_path())
        package_dir = Path(ivm_config.__file__).resolve().parent
        self.assertEqual(packaged, package_dir / 'data' / 'ivm_coordinates.json')
        self.assertTrue(packaged.is_file())
        repo_catalog = Path(__file__).resolve().parents[1] / 'configs' / 'ivm_coordinates.json'
        self.assertEqual(packaged.read_bytes(), repo_catalog.read_bytes())

    def test_default_catalog_loads_from_other_directory(self):
        source = Path(__file__).resolve().parents[1] / 'src'
        with tempfile.TemporaryDirectory() as directory:
            probe = (
                'from ivm_package.config import IVMConfig; '
                'config = IVMConfig(); '
                'assert config.get_sphere_count("tetrahedron", "1") == 4'
            )
            result = subprocess.run(
                [sys.executable, '-c', probe], cwd=directory,
                env={**os.environ, 'PYTHONPATH': str(source)},
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_json_export(self):
        """Test JSON export functionality"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_file = f.name

        try:
            self.ivm_coords.save_to_json(temp_file)

            # Verify file was created and contains valid JSON
            with open(temp_file, 'r') as f:
                data = json.load(f)

            self.assertIn('tetrahedron', data)
            self.assertIn('1', data['tetrahedron'])

        finally:
            if os.path.exists(temp_file):
                os.unlink(temp_file)

class TestIVMVisualizer(unittest.TestCase):
    """Test the IVM visualizer module"""

    def setUp(self):
        """Set up test fixtures"""
        self.visualizer = ivm_visualizer.IVMVisualizer()
        self.visualizer.load_coordinates()

    def test_visualizer_initialization(self):
        """Test visualizer initialization"""
        self.assertIsNone(self.visualizer.figure)
        self.assertIsNone(self.visualizer.ax)
        self.assertIsInstance(self.visualizer.polyhedron_data, dict)

    def test_coordinate_loading(self):
        """Test coordinate data loading"""
        # Should load without errors
        self.assertIsInstance(self.visualizer.polyhedron_data, dict)

        # Should have tetrahedron data
        self.assertIn('tetrahedron', self.visualizer.polyhedron_data)

    def test_setup_plot(self):
        """Test plot setup"""
        self.visualizer.setup_plot()

        self.assertIsNotNone(self.visualizer.figure)
        self.assertIsNotNone(self.visualizer.ax)
        self.assertEqual(self.visualizer.figure.get_label(), '')

    def test_polyhedron_plotting(self):
        """Render a real polyhedron plot to a temporary file."""
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'tetrahedron.png'
            self.visualizer.plot_polyhedron('tetrahedron', 1, save_path=str(output))
            with Image.open(output) as plot:
                self.assertEqual(plot.format, 'PNG')
                plot.verify()

    def test_invalid_requests_raise(self):
        with self.assertRaises(ValueError):
            self.visualizer.plot_polyhedron('not_a_polyhedron', 1)
        with self.assertRaises(ValueError):
            self.visualizer.plot_polyhedron('tetrahedron', 999)
        with self.assertRaises(ValueError):
            self.visualizer.animate_sphere_to_vector('tetrahedron', 999)
        with self.assertRaises(ValueError):
            self.visualizer.compare_polyhedrons([])

    def test_invalid_comparison_creates_no_output(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'comparison.png'
            with self.assertRaises(ValueError):
                self.visualizer.compare_polyhedrons(
                    [('tetrahedron', 1), ('not_a_polyhedron', 1)],
                    save_path=str(output),
                )
            self.assertFalse(output.exists())

    def test_batch_failure_raises(self):
        self.visualizer.coordinates = SimpleNamespace(
            list_polyhedrons=lambda: ['not_a_polyhedron'],
            list_frequencies=lambda _: [1],
        )
        with tempfile.TemporaryDirectory() as directory:
            previous = os.getcwd()
            os.chdir(directory)
            try:
                with self.assertRaises(RuntimeError):
                    self.visualizer.create_all_polyhedron_visualizations()
            finally:
                os.chdir(previous)

    def test_animation_frame_creation(self):
        """Test animation frame creation"""
        coords = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]

        frame = self.visualizer._create_animation_frame(coords, 0, 10)

        self.assertIn('coordinates', frame)
        self.assertIn('sphere_scale', frame)
        self.assertIn('vector_scale', frame)
        self.assertEqual(frame['sphere_scale'], 1.0)
        self.assertEqual(frame['vector_scale'], 0.0)

        # Test middle frame
        frame_mid = self.visualizer._create_animation_frame(coords, 5, 10)
        self.assertEqual(frame_mid['sphere_scale'], 0.5)
        self.assertEqual(frame_mid['vector_scale'], 0.5)

    def test_cli_saves_distinct_animation_frames(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'tetrahedron.gif'
            result = subprocess.run(
                [sys.executable, 'run.py', 'animate', 'tetrahedron', '1', '--frames', '3',
                 '--output', str(output)],
                cwd=root, env={**os.environ, 'MPLBACKEND': 'Agg'}, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            with Image.open(output) as animation:
                self.assertEqual(animation.format, 'GIF')
                self.assertEqual(animation.n_frames, 4)
                first_frame = animation.convert('RGBA').tobytes()
                animation.seek(3)
                self.assertNotEqual(animation.convert('RGBA').tobytes(), first_frame)

    def test_animation_uses_configured_frames_and_existing_figure(self):
        from ivm_system import IVMSystem

        system = IVMSystem()
        system.config = ivm_config.IVMConfig()
        system.config.visualization_config.animation_frames = 2
        system.visualizer.setup_plot(figsize=(4, 3))
        figure = system.visualizer.figure
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'tetrahedron.gif'
            system.animate_transformation('tetrahedron', '1', save_path=str(output))
            self.assertIs(system.visualizer.figure, figure)
            with Image.open(output) as animation:
                self.assertEqual(animation.n_frames, 3)

    def test_compare_polyhedrons(self):
        """Render a real comparison plot to a temporary file."""
        polyhedrons = [('tetrahedron', 1), ('cube', 1)]

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'comparison.png'
            self.visualizer.compare_polyhedrons(polyhedrons, save_path=str(output))
            with Image.open(output) as plot:
                self.assertEqual(plot.format, 'PNG')
                plot.verify()

    def test_documentation_creation(self):
        """Test documentation creation"""
        with tempfile.TemporaryDirectory() as temp_dir:
            self.visualizer.create_coordinate_documentation(temp_dir)

            # Check that files were created
            index_file = os.path.join(temp_dir, 'coordinates_index.md')
            tetra_file = os.path.join(temp_dir, 'tetrahedron_coordinates.md')

            self.assertTrue(os.path.exists(index_file))
            self.assertTrue(os.path.exists(tetra_file))

            docs = Path(__file__).resolve().parents[1] / 'docs'
            for shape in ('cube', 'tetrakaidecahedron'):
                name = f'{shape}_coordinates.md'
                self.assertEqual((Path(temp_dir) / name).read_text(), (docs / name).read_text())

            # Check content
            with open(index_file, 'r') as f:
                content = f.read()
                self.assertIn('IVM Polyhedron Coordinates Documentation', content)
                self.assertIn('Tetrahedron', content)

class TestIVMIntegration(unittest.TestCase):
    """Integration tests for the complete IVM system"""

    def test_cli_coordinate_documentation_destinations(self):
        root = Path(__file__).resolve().parents[1]
        coordinates = (root / 'configs/ivm_coordinates.json').read_bytes()
        expected_pages = {'coordinates_index.md'} | {
            f'{shape}_coordinates.md' for shape in json.loads(coordinates)
        }

        with tempfile.TemporaryDirectory() as directory:
            for launcher in (Path('run.py'), Path('src/ivm_system.py')):
                with self.subTest(launcher=launcher):
                    workspace = Path(directory) / launcher.stem
                    config_path = workspace / 'configs/ivm_coordinates.json'
                    config_path.parent.mkdir(parents=True)
                    config_path.write_bytes(coordinates)
                    default = workspace / 'outputs/docs'
                    default.mkdir(parents=True)
                    retained = default / 'index.html'
                    retained.write_bytes(b'Existing HTML index')
                    reference = workspace / 'docs/coordinates_index.md'
                    reference.parent.mkdir()
                    reference.write_bytes(b'Existing reference page')
                    custom = workspace / 'coordinate export' / 'pages'
                    command = [sys.executable, str(root / launcher), 'docs']
                    settings = dict(cwd=workspace, env={**os.environ, 'MPLBACKEND': 'Agg'},
                                    capture_output=True, text=True)

                    explicit = subprocess.run([*command, '--output', str(custom)], **settings)
                    self.assertEqual(explicit.returncode, 0, explicit.stdout + explicit.stderr)
                    self.assertEqual({page.name for page in custom.iterdir()}, expected_pages)
                    self.assertEqual(set(default.iterdir()), {retained})

                    automatic = subprocess.run(command, **settings)
                    self.assertEqual(automatic.returncode, 0, automatic.stdout + automatic.stderr)
                    self.assertEqual({page.name for page in default.iterdir()}, expected_pages | {'index.html'})
                    for page in expected_pages:
                        self.assertEqual((default / page).read_bytes(), (custom / page).read_bytes())
                    self.assertEqual(retained.read_bytes(), b'Existing HTML index')
                    self.assertEqual(reference.read_bytes(), b'Existing reference page')

    def test_cli_help_is_available_with_a_missing_catalog(self):
        launcher = Path(__file__).resolve().parents[1] / 'run.py'
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            output = root / 'output'
            result = subprocess.run(
                [sys.executable, str(launcher), '--help'],
                cwd=root,
                env={
                    **os.environ,
                    'IVM_CONFIG_FILE': str(root / 'missing-catalog.json'),
                    'IVM_OUTPUT_DIR': str(output),
                },
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('usage:', result.stdout)
            self.assertEqual(result.stderr, '')
            self.assertFalse(output.exists())

    def test_cli_invalid_inputs_exit_nonzero(self):
        root = Path(__file__).resolve().parents[1]
        settings = dict(cwd=root, env={**os.environ, 'MPLBACKEND': 'Agg'},
                        capture_output=True, text=True)
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'out.png'
            invalid = subprocess.run(
                [sys.executable, 'run.py', 'plot', 'not_a_polyhedron', '1',
                 '--output', str(output)], **settings)
            self.assertNotEqual(invalid.returncode, 0)
            self.assertFalse(output.exists())

            invalid_freq = subprocess.run(
                [sys.executable, 'run.py', 'plot', 'tetrahedron', '999'],
                **settings)
            self.assertNotEqual(invalid_freq.returncode, 0)

            invalid_compare = subprocess.run(
                [sys.executable, 'run.py', 'compare', '--comparisons',
                 'tetrahedron', '1', 'not_a_polyhedron', '1',
                 '--output', str(output)], **settings)
            self.assertNotEqual(invalid_compare.returncode, 0)
            self.assertFalse(output.exists())

    def test_system_and_visualizer_share_config(self):
        from ivm_system import IVMSystem

        system = IVMSystem()
        self.assertIs(system.visualizer.config, system.config)

    def test_comprehensive_output_respects_configured_root(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory) / 'work'
            workspace.mkdir()
            output_root = Path(directory) / 'custom'
            env = {**os.environ, 'MPLBACKEND': 'Agg', 'IVM_OUTPUT_DIR': str(output_root)}
            result = subprocess.run(
                [sys.executable, str(root / 'run.py'), 'html'],
                cwd=workspace, env=env, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(list(workspace.iterdir()), [])
            docs_dir = output_root / 'docs'
            self.assertIn('index.html', {path.name for path in docs_dir.iterdir()})

    def test_configured_plot_directory_is_used(self):
        from ivm_system import IVMSystem

        config = ivm_config.IVMConfig()
        with tempfile.TemporaryDirectory() as directory:
            config.output_paths.plots_dir = directory
            system = IVMSystem(config)
            system.plot_polyhedron('tetrahedron', '1')
            expected = Path(directory) / 'tetrahedron_f1.png'
            self.assertTrue(expected.exists())

    def test_environment_variables_configure_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            catalog = Path(directory) / 'catalog.json'
            catalog.write_bytes((Path(__file__).resolve().parents[1]
                                 / 'configs/ivm_coordinates.json').read_bytes())
            env = {
                'IVM_CONFIG_FILE': str(catalog),
                'IVM_OUTPUT_DIR': str(Path(directory) / 'out'),
                'IVM_DEBUG': '1',
            }
            with mock.patch.dict(os.environ, env):
                config = ivm_config.IVMConfig()
            self.assertEqual(config.config_file, str(catalog))
            self.assertTrue(config.debug)
            self.assertEqual(config.output_paths.plots_dir,
                             os.path.join(str(Path(directory) / 'out'), 'plots'))

    def test_coordinate_visualizer_integration(self):
        """Test that coordinates and visualizer work together"""
        # Create coordinates
        coords = ivm_coordinates.IVMCoordinates()

        # Create visualizer and load same data
        viz = ivm_visualizer.IVMVisualizer()
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_file = f.name

        try:
            coords.save_to_json(temp_file)
            viz.load_coordinates(temp_file)

            # Test that they have the same data
            self.assertEqual(
                len(coords.polyhedrons['tetrahedron']),
                len(viz.polyhedron_data['tetrahedron'])
            )

        finally:
            if os.path.exists(temp_file):
                os.unlink(temp_file)

    def test_coordinate_mathematical_properties(self):
        """Test mathematical properties of coordinates"""
        coords = ivm_coordinates.IVMCoordinates()
        tetra_data = coords.get_polyhedron('tetrahedron', 1)

        coordinates = np.array(tetra_data.coordinates)

        # Test that all coordinates have the same magnitude (unit vectors)
        magnitudes = np.linalg.norm(coordinates, axis=1)
        np.testing.assert_array_almost_equal(magnitudes, magnitudes[0], decimal=5)

        # Test orthogonality (vectors should be at 109.47 degrees to each other)
        for i in range(len(coordinates)):
            for j in range(i + 1, len(coordinates)):
                dot_product = np.dot(coordinates[i], coordinates[j])
                expected_angle = np.arccos(dot_product / (magnitudes[i] * magnitudes[j]))
                # Tetrahedral angle is approximately 109.47 degrees
                self.assertAlmostEqual(np.degrees(expected_angle), 109.47, delta=0.1)

class TestIVMPerformance(unittest.TestCase):
    """Performance tests for the IVM system"""

    def test_large_polyhedron_handling(self):
        """Test handling of large coordinate sets"""
        # Test with a moderately large tetrahedron (frequency 4)
        coords = ivm_coordinates.IVMCoordinates()

        # This should not take too long or use too much memory
        import time
        start_time = time.time()

        tetra_data = coords.get_polyhedron('tetrahedron', 4)
        end_time = time.time()

        # Should complete in reasonable time
        self.assertLess(end_time - start_time, 1.0)  # Less than 1 second

        # Should have reasonable number of coordinates
        self.assertLess(tetra_data.sphere_count, 1000)  # Reasonable upper bound

def run_all_tests():
    """Run all tests and return results"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestIVMCoordinates))
    suite.addTests(loader.loadTestsFromTestCase(TestIVMVisualizer))
    suite.addTests(loader.loadTestsFromTestCase(TestIVMIntegration))
    suite.addTests(loader.loadTestsFromTestCase(TestIVMPerformance))

    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result

if __name__ == "__main__":
    # Run tests when script is executed directly
    results = run_all_tests()

    # Print summary
    print(f"\n{'='*60}")
    print("TEST SUMMARY")
    print(f"{'='*60}")
    print(f"Tests run: {results.testsRun}")
    print(f"Failures: {len(results.failures)}")
    print(f"Errors: {len(results.errors)}")
    print(f"Success rate: {((results.testsRun - len(results.failures) - len(results.errors)) / results.testsRun * 100):.1f}%")

    if results.failures:
        print(f"\nFAILURES:")
        for test, traceback in results.failures:
            print(f"  - {test}: {traceback}")

    if results.errors:
        print(f"\nERRORS:")
        for test, traceback in results.errors:
            print(f"  - {test}: {traceback}")
