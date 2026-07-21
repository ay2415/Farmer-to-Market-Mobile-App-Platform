import os
import argparse
import json
import cv2
import numpy as np
from typing import Dict, Any, List

# Setup YOLOv8 detection
try:
    from ultralytics import YOLO
    HAS_YOLO = True
except ImportError:
    HAS_YOLO = False

class ProduceQualityInspector:
    def __init__(self, model_path: str = "best.pt"):
        self.model_path = model_path
        self.model = None
        if HAS_YOLO and os.path.exists(self.model_path):
            try:
                self.model = YOLO(self.model_path)
            except Exception as e:
                print(f"Warning: Failed to load YOLOv8 model from {model_path}: {e}")

    def preprocess(self, image_path: str) -> np.ndarray:
        """
        Load image and preprocess: resize to 640x640, convert BGR to RGB.
        """
        image = cv2.imread(image_path)
        if image is None:
            raise FileNotFoundError(f"Image not found at {image_path}")
            
        # Resize to 640x640 (standard YOLOv8 shape)
        resized = cv2.resize(image, (640, 640))
        # BGR -> RGB
        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        return rgb

    def analyze_freshness(self, image_rgb: np.ndarray, crop_type: str) -> float:
        """
        Calculate freshness using OpenCV color space checks (vibrancy, greenness,/redness index).
        """
        # Average color in HSV to check saturation/vibrancy
        hsv = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2HSV)
        sat_mean = np.mean(hsv[:, :, 1])
        val_mean = np.mean(hsv[:, :, 2])
        
        # Heuristics based on crop type
        if crop_type.lower() == "tomato":
            # Tomato is fresh when it has bright red color (high saturation in red ranges)
            freshness = (sat_mean / 255.0 * 50.0) + (val_mean / 255.0 * 50.0)
        elif crop_type.lower() in ["lettuce", "cabbage", "spinach"]:
            # Leafy greens are fresh when they are highly green and vibrant
            # Calculate green mask ratio
            lower_green = np.array([35, 40, 40])
            upper_green = np.array([85, 255, 255])
            mask = cv2.inRange(hsv, lower_green, upper_green)
            green_ratio = np.sum(mask == 255) / (640 * 640)
            freshness = green_ratio * 100.0
        else:
            # Generic produce vibrancy score
            freshness = sat_mean * 0.4 + val_mean * 0.4
            
        return max(50.0, min(100.0, freshness + 30.0)) # Scale to a reasonable 50-100 score for display

    def analyze_color_consistency(self, image_rgb: np.ndarray) -> float:
        """
        Measure color uniformity: standard deviation of Hue channel.
        (lower variance = more uniform color = higher score)
        """
        hsv = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2HSV)
        hue = hsv[:, :, 0]
        hue_std = np.std(hue)
        score = 100.0 - hue_std
        return max(50.0, min(100.0, score))

    def analyze_size_uniformity(self, image_rgb: np.ndarray) -> float:
        """
        Find contours of products to calculate size distribution.
        """
        gray = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        _, thresh = cv2.threshold(blurred, 60, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        areas = [cv2.contourArea(c) for c in contours if cv2.contourArea(c) > 500]
        if len(areas) > 1:
            std_dev = np.std(areas)
            mean_val = np.mean(areas)
            score = 100.0 - (std_dev / (mean_val + 1e-6) * 50.0)
            return max(50.0, min(100.0, score))
        return 95.0 # Default if only one/none items detected

    def detect_defects(self, image_rgb: np.ndarray) -> Tuple[List[Dict[str, Any]], float]:
        """
        Run YOLOv8 to detect cuts, bruises, mold, pest damage.
        Fallback to OpenCV contour asymmetry if YOLO model is not loaded.
        """
        defects = []
        defect_penalty = 0.0
        
        if self.model:
            results = self.model(image_rgb, verbose=False)
            defect_count = 0
            for r in results:
                for box in r.boxes:
                    cls_id = int(box.cls[0])
                    conf = float(box.conf[0])
                    name = self.model.names[cls_id]
                    
                    if any(kw in name.lower() for kw in ["bruise", "cut", "rot", "damage", "mold"]):
                        defect_count += 1
                        defects.append({
                            "type": name,
                            "count": 1,
                            "severity": "high" if conf > 0.8 else "medium"
                        })
            # 15 points penalty per defect up to 100%
            defect_penalty = min(100.0, defect_count * 15.0)
        else:
            # OpenCV heuristic fallback: identify irregular contours (rough edges)
            gray = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2GRAY)
            edges = cv2.Canny(gray, 100, 200)
            edge_density = np.sum(edges == 255) / (640 * 640)
            
            # High edge density in thresholded space suggests spots or physical damage
            if edge_density > 0.02:
                defects.append({
                    "type": "bruise/spot",
                    "count": int(edge_density * 100),
                    "severity": "minor"
                })
                defect_penalty = min(100.0, edge_density * 500.0)
                
        return defects, defect_penalty

    def inspect(self, image_path: str, crop_type: str = "Tomato") -> Dict[str, Any]:
        """
        Runs the complete quality inspection flow.
        """
        rgb = self.preprocess(image_path)
        
        freshness = self.analyze_freshness(rgb, crop_type)
        color = self.analyze_color_consistency(rgb)
        size = self.analyze_size_uniformity(rgb)
        defects, defect_penalty = self.detect_defects(rgb)
        
        # Score calculation matching blueprint formulas
        overall_score = (
            (freshness * 0.30) +
            (color * 0.25) +
            (size * 0.20) +
            ((100.0 - defect_penalty) * 0.25)
        )
        
        # Grading
        if overall_score >= 85:
            grade = "A"
        elif overall_score >= 70:
            grade = "B"
        elif overall_score >= 50:
            grade = "C"
        else:
            grade = "Reject"
            
        return {
            "crop_type": crop_type,
            "quality_score": round(overall_score, 1),
            "grade": grade,
            "metrics": {
                "freshness_score": round(freshness, 1),
                "color_consistency": round(color, 1),
                "size_uniformity": round(size, 1),
                "defect_penalty": round(defect_penalty, 1)
            },
            "defects_detected": defects,
            "disease_detected": any("rot" in d["type"] or "mold" in d["type"] for d in defects),
            "pest_symptoms": any("pest" in d["type"] for d in defects)
        }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Smart Farmer Quality Inspection standalone script")
    parser.add_argument("--image", type=str, required=True, help="Path to produce image file")
    parser.add_argument("--crop", type=str, default="Tomato", help="Type of crop (Tomato, Lettuce, etc.)")
    parser.add_argument("--model", type=str, default="best.pt", help="Path to YOLOv8 weights")
    args = parser.parse_args()
    
    try:
        inspector = ProduceQualityInspector(model_path=args.model)
        report = inspector.inspect(args.image, args.crop)
        print(json.dumps(report, indent=4))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
